"""Check the four-direction outlook as prose, not a new execution plan."""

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


class TestBulkSiliconProposedOutlookProtocol:
    """Narrative coverage supplies no material selection or calculation authority."""

    def test_chapter__develops_all_four_directions_with_dependencies(
        self, repository_root: Path
    ) -> None:
        root = repository_root / "calculations/Si/bulk/protocol"
        name = "proposed-outlook-and-physical-branch-dependencies"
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
            "Wigner--Seitz to Slater--Koster is not a relabeling",
            "Doping requires an aligned perturbation",
            "Electron--phonon reduction has more than one state-space index",
            "Polymer donor--acceptor labels define another physical question",
            "two-sided covariance, not single-space similarity",
            "does not expand that label or define an executable interface",
            "not an alignment algorithm or an extracted operator",
            "No coupling tensor or phonon calculation is reported here",
            "No monomer, sequence, morphology, charge state or material is selected",
        ]:
            assert phrase in words
        assert r"\includegraphics" not in text
        assert all(ord(c) >= 32 or c in "\n\r\t" for c in text)

    def test_physical_branches__does_not_convert_non_soc_into_acceptor_evidence(
        self, repository_root: Path
    ) -> None:
        text = (
            repository_root
            / "calculations/Si/bulk/protocol/chapters"
            / "proposed-outlook-and-physical-branch-dependencies.tex"
        ).read_text()
        words = " ".join(text.split())
        for phrase in [
            "v0.5 PBE scalar-relativistic stringent",
            "v0.4 PBE fully relativistic stringent",
            "A scalar host cannot be subtracted from a spinor doped operator",
            "Charged defects remain separately deferred",
            "No confirmation values were opened or inferred",
            "TD-BEL-003 remains open",
        ]:
            assert phrase in words

    def test_sources__records_planning_scope_and_unchanged_inputs(
        self, repository_root: Path
    ) -> None:
        value: JsonValue = json.loads(
            (
                repository_root
                / "calculations/Si/bulk/protocol"
                / "proposed-outlook-chapter-sources.json"
            ).read_bytes()
        )
        assert type(value) is dict
        for key in [
            "numerical_replay",
            "refitting_performed",
            "material_or_branch_selected",
            "source_window_remedy_selected",
            "settings_selected",
            "workflow_implemented",
            "confirmation_values_accessed",
            "formal_repo_access",
            "formal_changes",
            "new_gate_acceptance",
            "plot_regeneration",
            "publication_authorized",
        ]:
            assert value[key] is False
        sources, directions = value["sources"], value["directions"]
        assert type(sources) is list and len(sources) == 12
        assert type(directions) is list and len(directions) == 4
        for row in sources:
            assert type(row) is dict
            path = row["path"]
            assert type(path) is str
            data = (repository_root / path).read_bytes()
            assert len(data) == row["bytes"]
            assert hashlib.sha256(data).hexdigest() == row["sha256"]

    def test_crosswalk__covers_outlook_without_closing_remaining_editorial_work(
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
        assert index["S32"]["status"] == "COVERED"
        homes = index["S32"]["chapter_targets"]
        assert type(homes) is list
        assert any(
            type(p) is str
            and p.endswith("proposed-outlook-and-physical-branch-dependencies.tex")
            for p in homes
        )
        findings = {r["id"]: r for r in gaps if type(r) is dict}
        assert findings["G10"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G11"]["finding_disposition"] == "MUST_FIX"
        assert findings["G12"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert len(history) == 13
        last = history[10]
        assert type(last) is dict and last["resolved_documentation_gap"] == "G10"
        assert last["material_or_branch_selected"] is False
        assert last["workflow_implemented"] is False
