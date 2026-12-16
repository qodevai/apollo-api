"""Tests for the package version."""

import tomllib
from pathlib import Path

import qodev_apollo_api


def test_version_matches_pyproject():
    """``__version__`` follows pyproject.toml, so a release cannot leave it behind."""
    pyproject = tomllib.loads((Path(__file__).parents[1] / "pyproject.toml").read_text())
    assert qodev_apollo_api.__version__ == pyproject["project"]["version"]
