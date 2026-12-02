"""Check original files and input identities without running the diagnostic."""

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


class TestSavedConductionGaugeSensitivity:
    """File checks are not a numerical replay or physical validation."""

    def test_original_files__keep_all_three_identities(self) -> None:
        record: JsonValue = json.loads(
            (
                BULK / "protocol/path-migrations/conduction-gauge-001/migration.json"
            ).read_bytes()
        )
        assert type(record) is dict
        rows = record["files"]
        assert type(rows) is list and len(rows) == 3
        for row in rows:
            assert type(row) is dict
            old, new = row["old_path"], row["new_path"]
            assert type(old) is str and type(new) is str
            assert not (REPOSITORY / old).exists()
            payload = (REPOSITORY / new).read_bytes()
            assert len(payload) == row["bytes"]
            assert hashlib.sha256(payload).hexdigest() == row["sha256"]
        assert not (BULK / "analysis/conduction-frozen-gauge-sensitivity").exists()
        assert (
            hashlib.sha256(
                (ROOT / "gauge-sensitivity-result.json").read_bytes()
            ).hexdigest()
            == "dbe6198640b4901be4753aa1360866b4f45f8b3667d4f2a06d000f3520c76076"
        )

    def test_script_depth__still_identifies_the_same_bulk_folder(self) -> None:
        tree = ast.parse((ROOT / "run_analysis.py").read_bytes())
        assignments = [
            node
            for node in tree.body
            if isinstance(node, ast.Assign)
            and len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
            and node.targets[0].id == "BULK"
        ]
        assert len(assignments) == 1
        assert ast.dump(assignments[0]) == ast.dump(
            ast.parse("BULK = ROOT.parents[1]").body[0]
        )
        old = BULK / "analysis/conduction-frozen-gauge-sensitivity"
        assert ROOT.parents[1] == old.parents[1] == BULK

    def test_input_records__bind_all_four_unchanged_identities(self) -> None:
        tree = ast.parse((ROOT / "run_analysis.py").read_bytes())
        assignment = next(
            node
            for node in tree.body
            if isinstance(node, ast.Assign)
            and len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
            and node.targets[0].id == "EXPECTED_IDENTITIES"
        )
        # This reads only a literal identity table; it does not import the program.
        identities: dict[str, tuple[int, str]] = ast.literal_eval(assignment.value)
        assert type(identities) is dict and len(identities) == 4
        bindings: JsonValue = json.loads(
            (
                BULK
                / "protocol/path-migrations/conduction-gauge-001/input-bindings.json"
            ).read_bytes()
        )
        assert type(bindings) is dict
        structure = bindings["structure_path"]
        assert type(structure) is str
        payload = (REPOSITORY / structure).read_bytes()
        assert len(payload) == identities["structure"][0]
        assert hashlib.sha256(payload).hexdigest() == identities["structure"][1]
        external = bindings["external_inputs"]
        assert type(external) is list and len(external) == 3
        labels = {"structure"}
        for row in external:
            assert type(row) is dict
            label, inventory = row["label"], row["inventory"]
            field, relative = row["relative_path_field"], row["relative_path"]
            assert type(label) is str and type(inventory) is str
            assert type(field) is str and type(relative) is str
            assert label not in labels
            labels.add(label)
            expected = identities[label]
            assert (row["bytes"], row["sha256"]) == expected
            # The native payloads are external. Portable software tests check
            # their exact retained records; the move audit authenticates their
            # current stored bytes separately, without parsing matrix values.
            data = (REPOSITORY / inventory).read_bytes()
            assert hashlib.sha256(data).hexdigest() == row["inventory_sha256"]
            record: JsonValue = json.loads(data)
            assert type(record) is dict
            files = record["files"]
            assert type(files) is list
            matches = [
                item
                for item in files
                if type(item) is dict and item.get(field) == relative
            ]
            assert len(matches) == 1
            matched = matches[0]
            assert type(matched) is dict
            assert (matched["byte_size"], matched["sha256"]) == expected
        assert labels == set(identities)
