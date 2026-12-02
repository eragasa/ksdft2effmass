"""Check proposed-comparison documentation without constructing model data."""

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


class TestBulkSiliconComparisonHypothesesProtocol:
    """Documenting a hypothesis does not test it or authorize its execution."""

    def test_chapter__separates_families_hypotheses_and_evidence(
        self, repository_root: Path
    ) -> None:
        root = repository_root / "calculations/Si/bulk/protocol"
        name = "untested-reduction-families-and-source-hypotheses"
        text = (root / "chapters" / f"{name}.tex").read_text()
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
        assert all(ord(c) >= 32 or c in "\n\r\t" for c in text)
        words = " ".join(text.split())
        for phrase in [
            "Entrywise reduction",
            "Orbital-pair-distance reduction",
            "Orbital-channel reduction",
            "Three different symmetry interventions",
            "not automatically nested",
            "is not that representation",
            "No new band-resolved projectability array is calculated here",
            "not a universal silicon lower bound",
            "An available state is not a selected source",
            "No monotonic improvement",
            "TD-BEL-003 remains open",
        ]:
            assert phrase in words
        assert r"\includegraphics" not in text

    def test_sources__binds_retained_records_without_new_execution(
        self, repository_root: Path
    ) -> None:
        value: JsonValue = json.loads(
            (
                repository_root
                / "calculations/Si/bulk/protocol"
                / "comparison-hypotheses-chapter-sources.json"
            ).read_bytes()
        )
        assert type(value) is dict
        for key in [
            "bibliography_external_verification",
            "numerical_replay",
            "refitting_performed",
            "source_window_remedy_selected",
            "symmetry_actions_constructed",
            "confirmation_values_accessed",
            "formal_repo_access",
            "formal_changes",
            "new_gate_acceptance",
            "plot_regeneration",
        ]:
            assert value[key] is False
        sources = value["sources"]
        assert type(sources) is list and len(sources) == 14
        for row in sources:
            assert type(row) is dict
            name = row["path"]
            assert type(name) is str
            data = (repository_root / name).read_bytes()
            assert len(data) == row["bytes"]
            assert hashlib.sha256(data).hexdigest() == row["sha256"]

    def test_bibliography__copies_only_five_original_entries_verbatim(
        self, repository_root: Path
    ) -> None:
        root = repository_root / "calculations/Si/bulk/protocol"
        original = (
            repository_root
            / "docs/publications/papers"
            / "Ragasa2026icmsep/v1/references.bib"
        ).read_text()
        local = (root / "comparison-hypotheses-references.bib").read_text()
        entries = re.findall(r"@article\{([^,]+),.*?\n\}\n", local, re.S)
        assert entries == [
            "sakuma2013",
            "gresch2018",
            "zhi2022",
            "vitale2020",
            "qiao2023",
        ]
        for key in entries:
            start = original.index("@article{" + key + ",")
            end = original.index("\n}\n", start) + 3
            assert original[start:end] in local
        report = (root.parent / "technical-report/references.bib").read_text()
        assert all(re.search(r"@\w+\{" + key + ",", report) is None for key in entries)
        master = (root / "protocol.tex").read_text()
        assert r"\addbibresource{comparison-hypotheses-references.bib}" in master

    def test_crosswalk__closes_proposal_narrative_not_scientific_acceptance(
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
        units, gaps, history = (
            value["units"],
            value["gaps"],
            value["coverage_followups"],
        )
        assert type(units) is list and type(gaps) is list and type(history) is list
        index = {r["id"]: r for r in units if type(r) is dict}
        for key in ["P20", "P24", "P32", "P40", "P44", "P56"]:
            assert index[key]["status"] == "COVERED"
        assert index["S32"]["status"] == "COVERED"
        findings = {r["id"]: r for r in gaps if type(r) is dict}
        assert findings["G07"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G08"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G10"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G11"]["finding_disposition"] == "MUST_FIX"
        assert len(history) == 13
        last = history[8]
        assert type(last) is dict and last["resolved_documentation_gap"] == "G07"
        assert last["remedy_selected"] is False
