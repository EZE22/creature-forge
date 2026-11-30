"""Tests for the creature_forge package itself."""

import tomllib
from pathlib import Path

import creature_forge

# Path to pyproject.toml, found from this test file's location
# so the test works no matter which folder pytest is run from.
PYPROJECT_PATH = Path(__file__).parent.parent / "pyproject.toml"


def test_version_matches_pyproject() -> None:
    """The package version must match the version in pyproject.toml.

    Protects against a release where one version is bumped and the
    other is forgotten, so logs and builds report different versions.
    """
    with PYPROJECT_PATH.open("rb") as file:
        pyproject = tomllib.load(file)

    assert creature_forge.__version__ == pyproject["project"]["version"]
