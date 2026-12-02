"""Check saved bytes and file locations, without executing numerical programs."""

from __future__ import annotations

import ast
import hashlib
import json
import re
from pathlib import Path

import pytest

type JsonValue = (
    None | bool | int | float | str | list[JsonValue] | dict[str, JsonValue]
)

pytestmark = [pytest.mark.software_verification]
ROOT = Path(__file__).resolve().parents[1]
BULK = ROOT.parents[1]
REPOSITORY = ROOT.parents[4]


class TestSavedBandEdgeComparisons:
    """Preserve original plots, results, code, records and scientific prose."""

    @staticmethod
    def record() -> dict[str, JsonValue]:
        value: JsonValue = json.loads(
            (
                BULK / "protocol/path-migrations/band-edge-001/migration.json"
            ).read_bytes()
        )
        assert type(value) is dict
        return value

    def test_original_files__keep_all_sixty_identities(self) -> None:
        record = self.record()
        rows = record["files"]
        assert type(rows) is list and len(rows) == 60
        scripts: list[str] = []
        for row in rows:
            assert type(row) is dict
            old, new = row["old_path"], row["new_path"]
            assert type(old) is str and type(new) is str
            assert not (REPOSITORY / old).exists()
            payload = (REPOSITORY / new).read_bytes()
            assert len(payload) == row["bytes"]
            assert hashlib.sha256(payload).hexdigest() == row["sha256"]
            if new.endswith(".py"):
                scripts.append(Path(new).name)
        assert sorted(scripts) == [
            "render_figures_v2.py",
            "render_figures_v3.py",
            "render_multiband.py",
            "render_results.py",
            "run_analysis.py",
            "run_multiband_analysis.py",
        ]
        old_prefix = record["old_prefix"]
        assert type(old_prefix) is str
        assert not (BULK / old_prefix).exists()
        assert ROOT.parents[4] == BULK.parents[2]

    def test_checker__changes_only_one_location(self) -> None:
        record = self.record()
        sources, old, new = (
            record["sources"],
            record["old_prefix"],
            record["new_prefix"],
        )
        assert type(sources) is list and type(old) is str and type(new) is str
        row = sources[0]
        assert type(row) is dict
        current, original = row["path"], row["before_source"]
        assert type(current) is str and type(original) is str
        before = (REPOSITORY / original).read_bytes()
        assert hashlib.sha256(before).hexdigest() == row["before_sha256"]
        tree = ast.parse((REPOSITORY / current).read_bytes())
        matches = [
            node
            for node in ast.walk(tree)
            if isinstance(node, ast.Constant)
            and type(node.value) is str
            and new in node.value
        ]
        assert len(matches) == 1
        matches[0].value = matches[0].value.replace(new, old)
        assert ast.dump(tree) == ast.dump(ast.parse(before))

    def test_documents__change_only_paths_and_keep_all_twenty_two_plots(self) -> None:
        record = self.record()
        sources, old, new = (
            record["sources"],
            record["old_prefix"],
            record["new_prefix"],
        )
        assert type(sources) is list and len(sources) == 5
        assert type(old) is str and type(new) is str
        plots = 0
        for row in sources[1:]:
            assert type(row) is dict
            current, original = row["path"], row["before_source"]
            assert type(current) is str and type(original) is str
            path = REPOSITORY / current
            after = path.read_text()
            before = (REPOSITORY / original).read_bytes()
            assert hashlib.sha256(before).hexdigest() == row["before_sha256"]
            normalized = after
            if "displayed_path_change" in row:
                display = row["displayed_path_change"]
                assert type(display) is dict
                old_display, new_display = display["old"], display["new"]
                assert type(old_display) is str and type(new_display) is str
                assert normalized.count(new_display) == 1
                normalized = normalized.replace(new_display, old_display)
            assert normalized.count(new) > 0
            assert normalized.replace(new, old).encode() == before
            for figure in re.findall(
                r"\{([^{}\n]*evaluation/source-relative-band-edge/[^{}\n]*\.pdf)\}",
                after,
            ):
                resolved = figure.replace(
                    r"\calcroot", str(REPOSITORY / "calculations")
                )
                assert (path.parent / resolved).is_file()
                plots += 1
        assert plots == 22
