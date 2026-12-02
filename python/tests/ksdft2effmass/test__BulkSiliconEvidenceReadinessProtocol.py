"""Check evidence-owner prose without reconstructing numerical results."""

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


class TestBulkSiliconEvidenceReadinessProtocol:
    """Editorial coverage is not public availability or scientific acceptance."""

    def test_chapter__states_evidence_and_availability_boundaries(
        self, repository_root: Path
    ) -> None:
        root = repository_root / "calculations/Si/bulk/protocol"
        name = "cross-owner-evidence-and-publication-readiness"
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
        words = " ".join(text.split())
        for phrase in [
            "PIAB spectral calibration",
            "QHO spatial calibration",
            "Mathieu scalar precursor",
            "561 of the 2,805",
            "not all five-scale surfaces",
            "No disjoint validation retained",
            "216 cyclic modes, 91 removed negative-Nyquist modes and 125 ordinary",
            "not the 383 effective native translation set",
            "Nor does this local documentation step establish today's global absence",
            "public code repository",
            "No current deposition claim or DOI is authenticated here",
            "not an independent calculator run",
            "TD-BEL-003",
        ]:
            assert phrase in words
        assert r"\includegraphics" not in text
        assert all(ord(c) >= 32 or c in "\n\r\t" for c in text)

    def test_sources__binds_local_evidence_without_execution_or_deposition(
        self, repository_root: Path
    ) -> None:
        value: JsonValue = json.loads(
            (
                repository_root
                / "calculations/Si/bulk/protocol"
                / "evidence-readiness-chapter-sources.json"
            ).read_bytes()
        )
        assert type(value) is dict
        for key in [
            "numerical_replay",
            "independent_reconstruction_performed",
            "external_availability_survey",
            "public_deposition_performed",
            "doi_updated",
            "publication_authorized",
            "confirmation_values_accessed",
            "formal_repo_access",
            "formal_changes",
            "new_gate_acceptance",
            "plot_regeneration",
        ]:
            assert value[key] is False
        sources = value["sources"]
        assert type(sources) is list and len(sources) == 21
        for row in sources:
            assert type(row) is dict
            name = row["path"]
            assert type(name) is str
            data = (repository_root / name).read_bytes()
            assert len(data) == row["bytes"]
            assert hashlib.sha256(data).hexdigest() == row["sha256"]

    def test_inventory__keeps_twenty_four_distinct_record_scopes(
        self, repository_root: Path
    ) -> None:
        value: JsonValue = json.loads(
            (
                repository_root
                / "calculations/Si/bulk/protocol"
                / "evidence-readiness-chapter-sources.json"
            ).read_bytes()
        )
        assert type(value) is dict
        rows = value["owner_inventory"]
        assert type(rows) is list and len(rows) == 24
        labels: list[str] = []
        for row in rows:
            assert type(row) is dict
            name, path, boundary = (
                row["label"],
                row["local_record_surface"],
                row["boundary"],
            )
            assert type(name) is str and type(path) is str and type(boundary) is str
            assert name and boundary and (repository_root / path).exists()
            labels.append(name)
        assert len(set(labels)) == 24
        for name in [
            "Independent convention audit",
            "Atomic common-space gate",
            "Hopping Pareto synthesis",
            "Historical QE bootstrap record",
            "Read-only rank-four Wannier tutorial record",
        ]:
            assert name in labels

    def test_crosswalk__completes_narrative_not_publication_qualification(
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
        for key in [
            "P01",
            "P02",
            "P37",
            "P46",
            "P47",
            "P49",
            "P54",
            "P60",
            "P61",
            "P62",
            "P64",
            "P65",
            "S34",
            "S41",
        ]:
            assert index[key]["status"] == "COVERED"
        assert index["S32"]["status"] == "COVERED"
        findings = {r["id"]: r for r in gaps if type(r) is dict}
        assert findings["G08"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G10"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G11"]["finding_disposition"] == "MUST_FIX"
        assert len(history) == 13
        last = history[9]
        assert type(last) is dict and last["resolved_documentation_gap"] == "G08"
        assert last["publication_authorized"] is False
        assert last["public_deposition_performed"] is False
