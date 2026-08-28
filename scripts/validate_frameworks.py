#!/usr/bin/env python3
"""Validate all framework YAML scaffolds against the established five-beat schema."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import Any

import yaml

ROOT_REQUIRED: dict[str, type] = {
    "framework": str,
    "description": str,
    "default_aspect": str,
    "default_model": str,
    "default_duration": int,
    "default_quality": str,
    "beats": list,
    "audio": dict,
}
BEAT_REQUIRED: dict[str, type] = {
    "id": int,
    "name": str,
    "duration": int,
    "role": str,
    "prompt_template": str,
    "caption": str,
}
AUDIO_REQUIRED: dict[str, type] = {
    "mode": str,
    "music_vibe": str,
    "music_file": str,
    "caption_style": dict,
}
CAPTION_STYLE_REQUIRED: dict[str, type] = {
    "font": str,
    "size": int,
    "color": str,
    "stroke_color": str,
    "stroke_width": int,
    "position": str,
}


def is_expected_type(value: Any, expected_type: type) -> bool:
    """Return whether a value has the exact YAML scalar/container type expected."""
    return type(value) is expected_type


def validate_required_fields(
    value: Any, required_fields: dict[str, type], location: str
) -> list[str]:
    """Validate the required fields and their types in a mapping."""
    errors: list[str] = []
    if not isinstance(value, dict):
        return [f"{location}: expected a mapping, got {type(value).__name__}"]

    for key, expected_type in required_fields.items():
        key_location = f"{location}.{key}"
        if key not in value:
            errors.append(f"{key_location}: required key is missing")
            continue
        if not is_expected_type(value[key], expected_type):
            errors.append(
                f"{key_location}: expected {expected_type.__name__}, "
                f"got {type(value[key]).__name__}"
            )
        elif expected_type is str and not value[key].strip():
            errors.append(f"{key_location}: must be a non-empty string")
    return errors


def validate_framework(path: Path) -> list[str]:
    """Validate one framework YAML file and return any errors found."""
    try:
        with path.open(encoding="utf-8") as handle:
            document = yaml.safe_load(handle)
    except (OSError, yaml.YAMLError) as error:
        return [f"YAML could not be read: {error}"]

    errors = validate_required_fields(document, ROOT_REQUIRED, "root")
    if not isinstance(document, dict):
        return errors

    if is_expected_type(document.get("default_duration"), int) and document[
        "default_duration"
    ] <= 0:
        errors.append("root.default_duration: must be greater than zero")

    beats = document.get("beats")
    if not isinstance(beats, list):
        return errors
    if len(beats) != 5:
        errors.append(f"root.beats: expected exactly 5 beats, got {len(beats)}")

    for index, beat in enumerate(beats, start=1):
        beat_location = f"root.beats[{index}]"
        errors.extend(validate_required_fields(beat, BEAT_REQUIRED, beat_location))
        if not isinstance(beat, dict):
            continue
        if is_expected_type(beat.get("id"), int) and beat["id"] != index:
            errors.append(f"{beat_location}.id: expected {index}, got {beat['id']}")
        if is_expected_type(beat.get("duration"), int) and beat["duration"] <= 0:
            errors.append(f"{beat_location}.duration: must be greater than zero")

    audio = document.get("audio")
    errors.extend(validate_required_fields(audio, AUDIO_REQUIRED, "root.audio"))
    if not isinstance(audio, dict):
        return errors

    caption_style = audio.get("caption_style")
    errors.extend(
        validate_required_fields(
            caption_style, CAPTION_STYLE_REQUIRED, "root.audio.caption_style"
        )
    )
    if not isinstance(caption_style, dict):
        return errors

    if is_expected_type(caption_style.get("size"), int) and caption_style["size"] <= 0:
        errors.append("root.audio.caption_style.size: must be greater than zero")
    if (
        is_expected_type(caption_style.get("stroke_width"), int)
        and caption_style["stroke_width"] < 0
    ):
        errors.append("root.audio.caption_style.stroke_width: must be zero or greater")

    margin_keys = [
        key for key in ("margin_top", "margin_bottom") if key in caption_style
    ]
    if len(margin_keys) != 1:
        errors.append(
            "root.audio.caption_style: requires exactly one of margin_top or margin_bottom"
        )
    else:
        margin_key = margin_keys[0]
        margin = caption_style[margin_key]
        if not is_expected_type(margin, int):
            errors.append(
                f"root.audio.caption_style.{margin_key}: expected int, "
                f"got {type(margin).__name__}"
            )
        elif margin < 0:
            errors.append(f"root.audio.caption_style.{margin_key}: must be zero or greater")

    return errors


def main() -> int:
    """Run validation for every YAML framework in the target directory."""
    repository_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(
        description="Validate framework YAML files against the five-beat scaffold schema."
    )
    parser.add_argument(
        "framework_paths",
        nargs="*",
        type=Path,
        metavar="FRAMEWORK",
        help="Specific framework YAML files to validate (default: every frameworks/*.yaml file)",
    )
    arguments = parser.parse_args()

    if arguments.framework_paths:
        framework_files = arguments.framework_paths
        invalid_paths = [path for path in framework_files if not path.is_file()]
        if invalid_paths:
            for path in invalid_paths:
                print(f"ERROR: Framework file does not exist: {path}")
            return 2
    else:
        frameworks_dir = repository_root / "frameworks"
        framework_files = sorted(frameworks_dir.glob("*.yaml"))
        if not framework_files:
            print(f"ERROR: No .yaml files found in: {frameworks_dir}")
            return 2

    print(f"VALIDATING {len(framework_files)} framework file(s)")
    failures = 0
    for path in framework_files:
        errors = validate_framework(path)
        relative_path = path.relative_to(repository_root) if path.is_relative_to(repository_root) else path
        if errors:
            failures += 1
            print(f"FAIL {relative_path}")
            for error in errors:
                print(f"  - {error}")
        else:
            print(f"PASS {relative_path}")

    passed = len(framework_files) - failures
    if failures:
        print(f"RESULT: FAIL — {passed}/{len(framework_files)} file(s) conform to the schema.")
        return 1

    print(f"RESULT: PASS — {passed}/{len(framework_files)} file(s) conform to the schema.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
