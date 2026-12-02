"""Check the verification narrative's evidence and authority boundaries."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

import pytest

type JsonValue = (
    None | bool | int | float | str | list[JsonValue] | dict[str, JsonValue]
)

pytestmark = [pytest.mark.software_verification]


class TestBulkSiliconVerificationRetentionProtocol:
    """Preserve records without promoting authentication into scientific acceptance."""

    def test_chapter__keeps_six_sections_and_bounded_evidence_claims(
        self, repository_root: Path
    ) -> None:
        bulk = repository_root / "calculations/Si/bulk"
        text = (
            bulk / "protocol/chapters/verification-retention-and-human-decisions.tex"
        ).read_text()
        assert re.findall(r"\\section\{([^}]+)\}", text) == [
            "Abstract",
            "Introduction",
            "Theory",
            "Methodology",
            "Data and Results",
            "Discussion",
        ]
        assert (bulk / "protocol/protocol.tex").read_text().count(
            r"\input{chapters/verification-retention-and-human-decisions}"
        ) == 1
        words = " ".join(text.split())
        for phrase in [
            "independence after the common file-format boundary",
            "not an independent QE calculation",
            "not retrospectively passed",
            "not a third reconstruction",
            "not a claim of atomic transactions",
            "Geometric inventory is not completion",
            "HF2 allows typed unresolved",
            "not execution",
            "402-point values remain unopened",
        ]:
            assert phrase in words
        assert r"\path{.pi/checkpoints/}" in text
        assert r"\path{implemented-software-verification-only}" in text
        assert r"\texttt{NO\_BLOCKING\_FINDINGS}" in text

    def test_source_inventory__preserves_all_thirty_one_original_files(
        self, repository_root: Path
    ) -> None:
        path = (
            repository_root
            / "calculations/Si/bulk/protocol"
            / "verification-retention-chapter-sources.json"
        )
        value: JsonValue = json.loads(path.read_bytes())
        assert type(value) is dict
        for key in ["numerical_replay", "new_gate_acceptance", "source_changes"]:
            assert value[key] is False
        sources = value["sources"]
        assert type(sources) is list and len(sources) == 31
        for row in sources:
            assert type(row) is dict
            relative = row["path"]
            assert type(relative) is str
            data = (repository_root / relative).read_bytes()
            assert len(data) == row["bytes"]
            assert hashlib.sha256(data).hexdigest() == row["sha256"]

    def test_completion_receipts__bind_actual_outputs_without_closing_symmetry(
        self, repository_root: Path
    ) -> None:
        root = repository_root / "calculations/Si/bulk/reduction/common-space"
        producer = root / "rank-diagnosis/executions/csd1-run-001"
        completion: JsonValue = json.loads(
            (producer / "producer-completion.json").read_bytes()
        )
        assert type(completion) is dict
        assert completion["full_grid_reconstruction_complete"] is True
        assert completion["symmetry_inventory_complete"] is True
        evidence = completion["completed_evidence"]
        assert type(evidence) is list and len(evidence) == 2
        expected = {
            "complete-rank-reconstruction": "result.json",
            "symmetry-related-point-inventory": "point-inventory.json",
        }
        for row in evidence:
            assert type(row) is dict
            role, identity = row["role"], row["identity"]
            assert type(role) is str and type(identity) is dict
            name = identity["name"]
            assert type(name) is str and name == expected[role]
            data = (producer / name).read_bytes()
            assert len(data) == identity["byte_count"]
            assert hashlib.sha256(data).hexdigest() == identity["sha256"]
        result: JsonValue = json.loads((producer / "result.json").read_bytes())
        assert type(result) is dict
        assert (
            result["scientific_disposition"]
            == "blocked-orbital-alignment-rank-deficient-no-fit"
        )
        symmetry = result["CSD2"]
        assert type(symmetry) is dict and symmetry["outcome"] == "not-run"
        run = root / "independent-verification/executions/csd1v-run-002"
        manifest: JsonValue = json.loads((run / "manifest.json").read_bytes())
        assert type(manifest) is dict
        identity = manifest["result"]
        assert type(identity) is dict
        data = (run / "independent-verification.json").read_bytes()
        assert len(data) == identity["byte_count"]
        assert hashlib.sha256(data).hexdigest() == identity["sha256"]
        independent: JsonValue = json.loads(data)
        assert type(independent) is dict
        assert (
            independent["outcome"] == "independent-result-complete-pending-comparison"
        )
        correlation: JsonValue = json.loads(
            (run / "producer-correlation.json").read_bytes()
        )
        assert type(correlation) is dict
        assert (
            correlation["outcome"]
            == "rank-diagnosis-correlated-under-declared-contract"
        )
        assert correlation["mismatches"] == []
        assert "FileExistsError" in (run / "rejected-repeat.log").read_text()
