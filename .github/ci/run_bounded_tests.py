"""Run hosted pytest without the retained replay cases outside its execution scope."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

import pytest

_EXCLUSION_MANIFEST = Path(__file__).with_name("retained-replay-exclusions.txt")
# Change this only with a reviewed change to the admitted hosted test selection.
_REVIEWED_EXCLUSION_COUNT = 53
_PYTHON_ROOT = Path(__file__).resolve().parents[2] / "python"


@dataclass(frozen=True, slots=True)
class RetainedReplayExclusions:
    """Apply the reviewed exclusions by exact node ID after pytest marker selection."""

    node_ids: frozenset[str]

    @classmethod
    def from_manifest(cls, path: Path) -> RetainedReplayExclusions:
        """Load the version-controlled, fixed-cardinality exclusion list."""
        entries: set[str] = set()
        for line_number, line in enumerate(
            path.read_text(encoding="utf-8").splitlines(), 1
        ):
            node_id = line.strip()
            if not node_id or node_id.startswith("#"):
                continue
            path_text, _, case = node_id.partition("::")
            if (
                not path_text.startswith("tests/")
                or not path_text.endswith(".py")
                or ".." in PurePosixPath(path_text).parts
                or not case
            ):
                raise ValueError(
                    f"{path.name}:{line_number}: expected a pytest test node ID"
                )
            if node_id in entries:
                raise ValueError(
                    f"{path.name}:{line_number}: duplicate node ID: {node_id}"
                )
            entries.add(node_id)
        if len(entries) != _REVIEWED_EXCLUSION_COUNT:
            raise ValueError(
                f"{path.name}: expected {_REVIEWED_EXCLUSION_COUNT} exclusions, "
                f"found {len(entries)}"
            )
        return cls(frozenset(entries))

    @pytest.hookimpl(trylast=True)
    def pytest_collection_modifyitems(
        self, config: pytest.Config, items: list[pytest.Item]
    ) -> None:
        """Reject stale policy before test execution, then deselect exact matches."""
        excluded = [item for item in items if item.nodeid in self.node_ids]
        matched = {item.nodeid for item in excluded}
        missing = self.node_ids - matched
        if missing:
            detail = "\n".join(f"  {node_id}" for node_id in sorted(missing))
            pytest.exit(
                "Hosted exclusion IDs missing from the bounded collection:\n" + detail,
                returncode=pytest.ExitCode.USAGE_ERROR,
            )
        if len(excluded) != len(matched):
            pytest.exit(
                "Hosted exclusion IDs must each match exactly one collected test.",
                returncode=pytest.ExitCode.USAGE_ERROR,
            )
        items[:] = [item for item in items if item.nodeid not in self.node_ids]
        config.hook.pytest_deselected(items=excluded)


def main() -> int:
    """Use the same guarded selection for collection-only checks and test runs."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--collect-only", action="store_true")
    args = parser.parse_args()
    if Path.cwd() != _PYTHON_ROOT:
        parser.error(f"run from {_PYTHON_ROOT}")
    try:
        exclusions = RetainedReplayExclusions.from_manifest(_EXCLUSION_MANIFEST)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    pytest_args = ["-m", "not expensive", "tests"]
    if args.collect_only:
        pytest_args.extend(["--collect-only", "-q"])
    return int(pytest.main(pytest_args, plugins=[exclusions]))


if __name__ == "__main__":
    raise SystemExit(main())
