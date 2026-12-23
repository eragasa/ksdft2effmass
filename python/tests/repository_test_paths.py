"""Resolve repository-owned test inputs independently of test-module depth."""

from pathlib import Path


def repository_root_for_test(source: str) -> Path:
    """Locate the repository containing a test or its fixture declaration."""
    for parent in Path(source).resolve().parents:
        if (parent / "AGENTS.md").is_file() and (
            parent / "python" / "pyproject.toml"
        ).is_file():
            return parent
    raise RuntimeError(f"could not locate the repository root for {source}")
