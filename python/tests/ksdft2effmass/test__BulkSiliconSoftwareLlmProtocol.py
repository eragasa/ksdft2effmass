"""Check source-time software context without measuring repository size."""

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


class TestBulkSiliconSoftwareLlmProtocol:
    """Narrative coverage is not a stack audit or scientific acceptance."""

    def test_chapter__separates_types_checks_and_human_authority(
        self, repository_root: Path
    ) -> None:
        root = repository_root / "calculations/Si/bulk/protocol"
        chapter = "scientific-software-types-and-human-llm-development"
        text = (root / "chapters" / f"{chapter}.tex").read_text()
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
            rf"\input{{chapters/{chapter}}}"
        ) == 1
        words = " ".join(text.split())
        for phrase in [
            "not a universal prohibition on class refinement",
            "matrix coordinates only",
            "does not align bases, convert units",
            "no controlled comparison of assisted versus unassisted development",
            "not independently verified credentials",
            "not implemented",
            "402-point confirmation values remain unopened",
        ]:
            assert phrase in words
        assert r"\includegraphics" not in text

    def test_source_bindings__authenticates_only_local_inspected_sources(
        self, repository_root: Path
    ) -> None:
        value: JsonValue = json.loads(
            (
                repository_root
                / "calculations/Si/bulk/protocol"
                / "software-llm-chapter-sources.json"
            ).read_bytes()
        )
        assert type(value) is dict
        for key in [
            "counts_remeasured",
            "external_revisions_authenticated",
            "formal_repo_access",
            "formal_changes",
            "new_lean_build",
            "numerical_replay",
            "plot_regeneration",
            "new_gate_acceptance",
        ]:
            assert value[key] is False
        sources = value["sources"]
        assert type(sources) is list and len(sources) == 11
        for row in sources:
            assert type(row) is dict
            relative = row["path"]
            assert type(relative) is str
            assert not Path(relative).is_absolute() and ".." not in Path(relative).parts
            data = (repository_root / relative).read_bytes()
            assert len(data) == row["bytes"]
            assert hashlib.sha256(data).hexdigest() == row["sha256"]

    def test_historical_inventory__preserves_source_values_and_revision_limits(
        self, repository_root: Path
    ) -> None:
        value: JsonValue = json.loads(
            (
                repository_root
                / "calculations/Si/bulk/protocol"
                / "software-llm-chapter-sources.json"
            ).read_bytes()
        )
        assert type(value) is dict
        inventory = value["historical_inventory"]
        assert type(inventory) is dict
        assert inventory["python_physical_lines"] == {
            "ksd": 216261,
            "physkit": 46469,
            "simulations": 36971,
            "optimization_numerics": 20842,
            "reported_total": 320543,
        }
        assert inventory["lean_physical_lines"] == 24870
        assert inventory["proved_manifest_rows"] == 956
        assert inventory["theorem_rows"] == 858 and inventory["lemma_rows"] == 98
        assert inventory["formal_source_time_revision"] == (
            "80145602d4d84e26a4c5ccd7bbd362618598e39b"
        )
        scope = inventory["scope"]
        assert type(scope) is str and "No full four-repository revision ledger" in scope

    def test_crosswalk__resolves_context_without_claiming_full_coverage(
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
        for key in ["S07", "S08", "S09", "S10", "S11", "S29"]:
            assert index[key]["status"] == "COVERED"
        assert index["S32"]["status"] == "COVERED"
        findings = {r["id"]: r for r in gaps if type(r) is dict}
        assert findings["G09"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G05"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G06"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G07"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G08"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G10"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G11"]["finding_disposition"] == "MUST_FIX"
        history = value["coverage_followups"]
        assert type(history) is list and len(history) == 13
        last = history[4]
        assert type(last) is dict
        assert last["counts_remeasured"] is False
        assert last["formal_changes"] is False and last["numerical_replay"] is False
