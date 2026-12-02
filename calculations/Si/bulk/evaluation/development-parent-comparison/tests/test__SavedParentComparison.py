"""Check saved files and path-only code edits, without running the comparison."""

from __future__ import annotations

import ast
import hashlib
import json
from pathlib import Path

import pytest

type JsonValue = (
    None | bool | int | float | str | list[JsonValue] | dict[str, JsonValue]
)

pytestmark = [pytest.mark.software_verification]
ROOT = Path(__file__).resolve().parents[1]
BULK = ROOT.parents[1]
REPOSITORY = BULK.parents[2]


class TestSavedParentComparison:
    """Preserve the two saved versions and restrict readers to location changes."""

    @staticmethod
    def record() -> dict[str, JsonValue]:
        value: JsonValue = json.loads(
            (
                BULK / "protocol/path-migrations/parent-comparison-001/migration.json"
            ).read_bytes()
        )
        assert type(value) is dict
        return value

    def test_original_files__keep_all_five_recorded_identities(self) -> None:
        files = self.record()["files"]
        assert type(files) is list and len(files) == 5
        for row in files:
            assert type(row) is dict
            old, new = row["old_path"], row["new_path"]
            assert type(old) is str and type(new) is str
            assert not (REPOSITORY / old).exists()
            data = (REPOSITORY / new).read_bytes()
            assert len(data) == row["byte_size"]
            assert hashlib.sha256(data).hexdigest() == row["sha256"]
        assert ROOT.parents[4] == REPOSITORY

    def test_readers__change_only_the_declared_input_location(self) -> None:
        changes = self.record()["code_changes"]
        assert type(changes) is list and len(changes) == 4
        for row in changes:
            assert type(row) is dict
            current, previous = row["path"], row["before_source"]
            old, new = row["old_literal"], row["new_literal"]
            assert type(current) is str and type(previous) is str
            before = (REPOSITORY / previous).read_bytes()
            assert hashlib.sha256(before).hexdigest() == row["before_sha256"]
            after = ast.parse((REPOSITORY / current).read_text())
            # The later input-folder move changes one additional location in
            # the same current Pareto reader; retain this earlier move's scope.
            if current.endswith("hopping-pareto-synthesis/run_analysis.py"):
                inventory_locations = [
                    node
                    for node in ast.walk(after)
                    if isinstance(node, ast.Constant)
                    and node.value
                    == "evaluation/development-parent-comparison/inputs/withheld-kpoint-manifest.json"
                ]
                assert len(inventory_locations) == 1
                inventory_locations[
                    0
                ].value = "analysis/withheld-parent-validation-preflight/withheld-kpoint-manifest.json"
            assignments = row["assignment_changes"]
            assert type(assignments) is list
            for change in assignments:
                assert type(change) is dict
                name = change["name"]
                previous_expression = change["old_expression"]
                current_expression = change["new_expression"]
                preserved_path = change["preserved_path"]
                assert type(name) is str
                assert (
                    type(previous_expression) is str and type(current_expression) is str
                )
                assert type(preserved_path) is str
                matches = [
                    node
                    for node in after.body
                    if isinstance(node, ast.Assign)
                    and isinstance(node.targets[0], ast.Name)
                    and node.targets[0].id == name
                ]
                assert len(matches) == 1
                assert ast.dump(matches[0].value) == ast.dump(
                    ast.parse(current_expression, mode="eval").body
                )
                assert (
                    hashlib.sha256(
                        (REPOSITORY / preserved_path).read_bytes()
                    ).hexdigest()
                    == change["sha256"]
                )
                matches[0].value = ast.parse(previous_expression, mode="eval").body
            if old is not None:
                assert type(old) is str and type(new) is str
                replacements = [
                    node
                    for node in ast.walk(after)
                    if isinstance(node, ast.Constant) and node.value == new
                ]
                assert len(replacements) == 1
                replacements[0].value = old
            else:
                assert new is None
            assert ast.dump(after) == ast.dump(ast.parse(before))
