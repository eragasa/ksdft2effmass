"""Dependency evidence for the effect-free local runtime boundary."""

from __future__ import annotations

import ast
from pathlib import Path

from repository_test_paths import repository_root_for_test

_RUNTIME_ROOT = (
    (repository_root_for_test(__file__) / "python")
    / "src"
    / "ksdft2effmass"
    / "workflows"
    / "v2"
    / "runtime"
)
_FORBIDDEN = {
    "fastapi",
    "httpx",
    "projectkoios",
    "ksdft2effmass.workflows.v2.petrinet",
    "random",
    "requests",
    "socket",
    "subprocess",
    "time",
}


def imported_modules(path: Path) -> set[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    imported: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imported.update(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module is not None:
            imported.add(node.module)
    return imported


class TestRuntimeDependencyBoundary:
    """Verify runtime dependency boundaries."""

    @staticmethod
    def test__local_runtime__has_no_effect_or_cpn_dependencies() -> None:
        modules = {
            module
            for path in _RUNTIME_ROOT.glob("*.py")
            for module in imported_modules(path)
        }

        assert not {
            forbidden
            for forbidden in _FORBIDDEN
            if any(
                module == forbidden or module.startswith(f"{forbidden}.")
                for module in modules
            )
        }
