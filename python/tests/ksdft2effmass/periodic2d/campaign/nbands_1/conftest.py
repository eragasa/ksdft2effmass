"""Shared input bytes for the isolated-band definition and codec contracts."""

from pathlib import Path

import pytest


@pytest.fixture(scope="module")
def retained_input(repository_root: Path) -> bytes:
    """Read the tracked version-one input independently of test module depth."""
    return (
        repository_root
        / "python/tests/resources/historical_calculations/periodic-2d-repository"
        / "calculations/research-monograph/periodic-2d/input.json"
    ).read_bytes()
