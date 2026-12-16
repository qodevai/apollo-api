"""Tests for the package version."""

import importlib
import importlib.metadata
import tomllib
from pathlib import Path

import pytest

import qodev_apollo_api


def test_version_matches_pyproject():
    """``__version__`` follows pyproject.toml, so a release cannot leave it behind."""
    pyproject = tomllib.loads((Path(__file__).parents[1] / "pyproject.toml").read_text())
    assert qodev_apollo_api.__version__ == pyproject["project"]["version"]


def test_import_works_without_installed_metadata(monkeypatch: pytest.MonkeyPatch):
    """Importing from a source checkout must not crash; the version says it is unknown."""

    def not_installed(name: str) -> str:
        raise importlib.metadata.PackageNotFoundError(name)

    with monkeypatch.context() as patch:
        patch.setattr(importlib.metadata, "version", not_installed)
        assert importlib.reload(qodev_apollo_api).__version__ == "0.0.0+unknown"
    importlib.reload(qodev_apollo_api)
