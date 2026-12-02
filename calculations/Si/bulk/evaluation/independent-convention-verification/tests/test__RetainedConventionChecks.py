"""Preserve saved files and input locations without rerunning numerical checks."""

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
REPOSITORY = ROOT.parents[4]


class TestRetainedConventionChecks:
    """Keep the original report, code and instructions identifiable after moving."""

    def test_manifest__keeps_its_original_bytes(self) -> None:
        assert hashlib.sha256((ROOT / "manifest.json").read_bytes()).hexdigest() == (
            "7b85ebd9d9cfd534e42519e491344ad561aa03c99bc71d3491ac9105142f79ec"
        )

    def test_saved_files__match_the_original_manifest(self) -> None:
        manifest: JsonValue = json.loads((ROOT / "manifest.json").read_bytes())
        assert type(manifest) is dict
        artifacts = manifest["artifacts"]
        assert type(artifacts) is list and len(artifacts) == 4
        for row in artifacts:
            assert type(row) is dict
            old_path = row["path"]
            assert type(old_path) is str
            name = Path(old_path).name
            assert name in {
                "result.json",
                "conversion-ledger.json",
                "run_audit.py",
                "README.md",
            }
            path = (
                ROOT / "preserved-source/README.md.txt"
                if name == "README.md"
                else (
                    REPOSITORY / "calculations/Si/bulk/protocol/path-migrations/"
                    "band-edge-001/preserved-source/calculations__Si__bulk__evaluation__"
                    "independent-convention-verification__run_audit.py.txt"
                    if name == "run_audit.py"
                    else ROOT / name
                )
            )
            payload = path.read_bytes()
            assert type(row["bytes"]) is int
            assert len(payload) == row["bytes"]
            assert hashlib.sha256(payload).hexdigest() == row["sha256"]

    def test_input_locations__still_resolve_to_the_same_saved_data(self) -> None:
        assert not (
            REPOSITORY
            / "calculations/Si/bulk/analysis/c6-b20-w21-independent-convention-audit"
        ).exists()
        tree = ast.parse((ROOT / "run_audit.py").read_text())
        identities = {
            node.targets[0].id: node.value.value
            for node in tree.body
            if isinstance(node, ast.Assign)
            and isinstance(node.targets[0], ast.Name)
            and isinstance(node.value, ast.Constant)
            and type(node.value.value) is str
        }
        for key, relative in (
            (
                "MASS_RESULT_SHA256",
                "evaluation/source-relative-band-edge/result.json",
            ),
            (
                "GAUGE_RESULT_SHA256",
                "analysis/c6-b20-w21-gauge-alignment-locality/result.json",
            ),
        ):
            payload = (REPOSITORY / "calculations/Si/bulk" / relative).read_bytes()
            assert hashlib.sha256(payload).hexdigest() == identities[key]
