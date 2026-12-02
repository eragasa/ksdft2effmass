"""Verify the saved development inputs and location-only reader changes."""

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


class TestSavedDevelopmentInputs:
    """No input regeneration, numerical comparison or calculator execution."""

    @staticmethod
    def record() -> dict[str, JsonValue]:
        value: JsonValue = json.loads(
            (
                BULK / "protocol/path-migrations/development-inputs-001/migration.json"
            ).read_bytes()
        )
        assert type(value) is dict
        return value

    def test_original_inputs__keep_all_eight_identities(self) -> None:
        files = self.record()["files"]
        assert type(files) is list and len(files) == 8
        for row in files:
            assert type(row) is dict
            old, new = row["old_path"], row["new_path"]
            assert type(old) is str and type(new) is str
            assert not (REPOSITORY / old).exists()
            payload = (REPOSITORY / new).read_bytes()
            assert len(payload) == row["byte_size"]
            assert hashlib.sha256(payload).hexdigest() == row["sha256"]
        assert not (BULK / "analysis/withheld-parent-validation-preflight").exists()
        assert (
            hashlib.sha256(
                (ROOT / "inputs/withheld-kpoint-manifest.json").read_bytes()
            ).hexdigest()
            == "754bce5030ef0e34eb092406b27d9094287b4f749e358ef36404040f44b8d2b4"
        )

    def test_readers__change_only_the_exact_declared_location(self) -> None:
        record = self.record()
        changes = record["code_changes"]
        old, new, route = (
            record["old_literal"],
            record["new_literal"],
            record["route_statement"],
        )
        assert type(old) is str and type(new) is str and type(route) is str
        assert type(changes) is list and len(changes) == 4
        for row in changes:
            assert type(row) is dict
            current, previous = row["path"], row["before_source"]
            assert type(current) is str and type(previous) is str
            before = (REPOSITORY / previous).read_bytes()
            assert hashlib.sha256(before).hexdigest() == row["before_sha256"]
            after = ast.parse((REPOSITORY / current).read_text())
            if row["kind"] == "constant":
                matches = [
                    node
                    for node in ast.walk(after)
                    if isinstance(node, ast.Constant) and node.value == new
                ]
                assert len(matches) == 1
                matches[0].value = old
            else:
                assert row["kind"] == "explicit-source-path"
                function = next(
                    node
                    for node in after.body
                    if isinstance(node, ast.FunctionDef) and node.name == "source_path"
                )
                assert ast.dump(function.body[1]) == ast.dump(ast.parse(route).body[0])
                function.body.pop(1)
            assert ast.dump(after) == ast.dump(ast.parse(before))
