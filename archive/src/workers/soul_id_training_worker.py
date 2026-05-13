"""Soul ID training worker.

Runs in a background thread (or, in production, on the worker Railway service)
to long-poll the Higgsfield CLI through a multi-minute training job without
blocking the API event loop.

Sequence:
  1. Download every image_url to a temp dir (fail row early if any download fails).
  2. `higgsfield soul-id create --soul-2 --image x5+` → returns a soul_id.
  3. `higgsfield soul-id wait <soul_id> --timeout 30m` → blocks until ready.
  4. Update tenant_soul_ids row to `ready` (with higgsfield_id) or `failed` (with error).
  5. Always cleanup temp files.

Errors are caught and persisted; the worker should never silently die.
"""

from __future__ import annotations

import os
import shutil
import tempfile
from typing import Sequence

import structlog

from src.services import higgsfield_cli, soul_id_service

logger = structlog.get_logger(__name__)


def run_training_job(*, record_id: str, display_name: str, image_urls: Sequence[str]) -> None:
    """Entry point used by `soul_id_service._spawn_training_worker`."""
    log = logger.bind(record_id=record_id, display_name=display_name)
    workdir = tempfile.mkdtemp(prefix=f"soul-id-{record_id[:8]}-")
    local_paths: list[str] = []

    try:
        # 1. Download every image first. Fail fast if any download fails — we
        # haven't called the CLI yet, so no credits are spent.
        log.info("soul_id_training_download_start", url_count=len(image_urls))
        try:
            for idx, url in enumerate(image_urls):
                # Best-effort suffix detection; default to .jpg.
                ext = ".jpg"
                lower = url.lower().split("?", 1)[0]
                for candidate in (".png", ".jpg", ".jpeg", ".webp", ".heic"):
                    if lower.endswith(candidate):
                        ext = candidate
                        break
                local_path = higgsfield_cli.download_to_tempfile(url, suffix=ext)
                # Move the temp-file into our workdir so cleanup is one rmtree.
                target = os.path.join(workdir, f"img_{idx:02d}{ext}")
                os.replace(local_path, target)
                local_paths.append(target)
        except Exception as exc:
            log.warning("soul_id_training_download_failed", error=str(exc))
            soul_id_service.mark_record_failed(
                record_id=record_id, error=f"image download failed: {exc}"
            )
            return

        # 2. Kick off training.
        log.info("soul_id_training_create_start")
        try:
            soul_id = higgsfield_cli.create_soul_id(
                display_name=display_name, image_paths=local_paths
            )
        except Exception as exc:
            log.warning("soul_id_training_create_failed", error=str(exc))
            soul_id_service.mark_record_failed(
                record_id=record_id, error=f"CLI create failed: {exc}"
            )
            return

        # 3. Wait for completion.
        log.info("soul_id_training_wait_start", soul_id=soul_id)
        try:
            higgsfield_cli.wait_soul_id(soul_id=soul_id, timeout_minutes=30)
        except Exception as exc:
            log.warning("soul_id_training_wait_failed", soul_id=soul_id, error=str(exc))
            soul_id_service.mark_record_failed(
                record_id=record_id, error=f"CLI wait failed: {exc}"
            )
            return

        # 4. Mark ready.
        soul_id_service.mark_record_ready(record_id=record_id, higgsfield_id=soul_id)
        log.info("soul_id_training_complete", soul_id=soul_id)

    except Exception as exc:
        # Catch-all so the worker thread never silently dies without persistence.
        log.exception("soul_id_training_unhandled", error=str(exc))
        try:
            soul_id_service.mark_record_failed(
                record_id=record_id, error=f"unhandled worker error: {exc}"
            )
        except Exception:
            log.exception("soul_id_training_persistence_failed")
    finally:
        # 5. Cleanup.
        try:
            shutil.rmtree(workdir, ignore_errors=True)
        except Exception as exc:
            log.warning("soul_id_training_cleanup_failed", workdir=workdir, error=str(exc))
