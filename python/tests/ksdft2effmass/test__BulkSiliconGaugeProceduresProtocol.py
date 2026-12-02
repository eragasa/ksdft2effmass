"""Verify representation prose and identities without replaying Fourier analysis."""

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


class TestBulkSiliconGaugeProceduresProtocol:
    """Missing numerical operands and historical disagreements remain explicit."""

    def test_chapter__keeps_six_sections_and_mathematical_route_boundaries(
        self, repository_root: Path
    ) -> None:
        root = repository_root / "calculations/Si/bulk/protocol"
        name = "silicon-representation-and-gauge-procedures"
        text = (root / "chapters" / f"{name}.tex").read_text()
        assert all(ord(c) >= 32 or c in "\n\r\t" for c in text)
        assert re.findall(r"\\section\{([^}]+)\}", text) == [
            "Abstract",
            "Introduction",
            "Theory",
            "Methodology",
            "Data and Results",
            "Discussion",
        ]
        assert (root / "protocol.tex").read_text().count(
            rf"\input{{chapters/{name}}}"
        ) == 1
        words = " ".join(text.split())
        for phrase in [
            "Hermitian part must not disappear",
            "generally quartic problem",
            "pair is $(j-1,j)$",
            "Reversing layers is not the same attack",
            "not physical Cartesian bond vectors",
            "nulls mean unavailable operands",
            "not the atomic-projection overlap gate",
            "which remain unopened",
        ]:
            assert phrase in words
        assert r"\includegraphics" not in text

    def test_sources__preserves_inspected_inputs_without_new_acceptance(
        self, repository_root: Path
    ) -> None:
        value: JsonValue = json.loads(
            (
                repository_root
                / "calculations/Si/bulk/protocol"
                / "silicon-gauge-procedures-chapter-sources.json"
            ).read_bytes()
        )
        assert type(value) is dict
        for key in [
            "numerical_replay",
            "plot_regeneration",
            "formal_repo_access",
            "formal_changes",
            "historical_executable_reauthenticated",
            "new_gate_acceptance",
        ]:
            assert value[key] is False
        sources = value["sources"]
        assert type(sources) is list and len(sources) == 14
        for row in sources:
            assert type(row) is dict
            relative = row["path"]
            assert type(relative) is str
            data = (repository_root / relative).read_bytes()
            assert len(data) == row["bytes"]
            assert hashlib.sha256(data).hexdigest() == row["sha256"]

    def test_control_disagreements__does_not_silently_reconcile_original_sources(
        self, repository_root: Path
    ) -> None:
        root = repository_root / "calculations/Si/bulk"
        value: JsonValue = json.loads(
            (
                root / "protocol/silicon-gauge-procedures-chapter-sources.json"
            ).read_bytes()
        )
        assert type(value) is dict
        rows = value["source_disagreements"]
        assert type(rows) is list and len(rows) == 2
        row = rows[0]
        assert type(row) is dict
        assert row["protocol"] == {
            "rule": "maximum",
            "rank_pair": [1e-12, 1e-10],
            "transport_pair": [1e-10, 1e-12],
        }
        assert row["saved_request"] == {
            "rule": "additive",
            "rank_pair": [1e-12, 1e-10],
            "transport_pair": [1e-12, 1e-10],
        }
        request: JsonValue = json.loads(
            (
                root / "analysis/c6-b20-w21-gauge-alignment-locality/request.json"
            ).read_bytes()
        )
        assert type(request) is dict
        policy = request["analysis_policy"]
        assert type(policy) is dict
        tolerance = policy["procrustes_tolerance"]
        assert type(tolerance) is dict and tolerance["rank_cutoff_rule"] == "additive"
        assert policy["transport_rank_absolute"] == 1e-12
        assert policy["transport_rank_relative"] == 1e-10
        ledger: JsonValue = json.loads(
            (
                root
                / "evaluation/independent-convention-verification"
                / "conversion-ledger.json"
            ).read_bytes()
        )
        assert type(ledger) is dict
        records = ledger["records"]
        assert type(records) is list
        first = records[0]
        assert type(first) is dict
        assert first["action"] == "removed_negative_nyquist"
        assert first["reference_power_per_state_ev2"] is None
        assert first["attacked_identity_power_per_state_ev2"] is None

    def test_crosswalk__resolves_definitions_not_numerical_reconstruction(
        self, repository_root: Path
    ) -> None:
        value: JsonValue = json.loads(
            (
                repository_root
                / "calculations/Si/bulk/protocol"
                / "icmsep-coverage-crosswalk.json"
            ).read_bytes()
        )
        assert type(value) is dict
        assert value["scientific_acceptance"] is False
        assert value["review_outcome"] == "CHANGES_REQUIRED"
        units, gaps = value["units"], value["gaps"]
        assert type(units) is list and type(gaps) is list
        index = {r["id"]: r for r in units if type(r) is dict}
        for key in ["P05", "P06", "P07", "P21", "P22", "P55", "S05", "S37"]:
            assert index[key]["status"] == "COVERED"
        assert index["P20"]["status"] == "COVERED"
        assert index["S32"]["status"] == "COVERED"
        findings = {r["id"]: r for r in gaps if type(r) is dict}
        assert findings["G05"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G06"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G07"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G08"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G10"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G11"]["finding_disposition"] == "MUST_FIX"
        history = value["coverage_followups"]
        assert type(history) is list and len(history) == 13
