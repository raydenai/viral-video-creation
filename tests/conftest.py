"""Shared fixtures for completely offline lab command tests."""

from __future__ import annotations

import importlib.util
import socket
import sys
import urllib.request
import uuid
from pathlib import Path
from types import ModuleType
from typing import Callable

import pytest

from services import higgsfield_cli


REPO_ROOT = Path(__file__).resolve().parents[1]
LAB_DIR = REPO_ROOT / "lab"


@pytest.fixture
def load_lab_module() -> Callable[[str], ModuleType]:
    """Load a lab script afresh so tests can safely patch its module globals."""

    loaded: list[str] = []

    def _load(name: str) -> ModuleType:
        module_name = f"offline_test_{name}_{uuid.uuid4().hex}"
        spec = importlib.util.spec_from_file_location(module_name, LAB_DIR / f"{name}.py")
        assert spec and spec.loader
        module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = module
        loaded.append(module_name)
        spec.loader.exec_module(module)
        return module

    yield _load

    for module_name in loaded:
        sys.modules.pop(module_name, None)


@pytest.fixture
def invoke_main(monkeypatch: pytest.MonkeyPatch) -> Callable[[ModuleType, list[str]], int]:
    """Invoke a script's ``main`` using command-line arguments supplied by a test."""

    def _invoke(module: ModuleType, argv: list[str]) -> int:
        monkeypatch.setattr(sys, "argv", [str(module.__file__), *argv])
        return module.main()

    return _invoke


@pytest.fixture(autouse=True)
def block_external_access(monkeypatch: pytest.MonkeyPatch) -> None:
    """Make any accidental network or Higgsfield CLI use fail the test immediately."""

    def _blocked(*_args: object, **_kwargs: object) -> object:
        raise AssertionError("offline test attempted external access")

    monkeypatch.setattr(urllib.request, "urlopen", _blocked)
    monkeypatch.setattr(socket, "create_connection", _blocked)
    monkeypatch.setattr(higgsfield_cli, "_run_cli", _blocked)
