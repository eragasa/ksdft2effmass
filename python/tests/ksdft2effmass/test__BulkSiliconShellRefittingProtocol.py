"""Check shell/refit documentation without evaluating a candidate Hamiltonian."""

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


class TestBulkSiliconShellRefittingProtocol:
    """Narrative completion is not optimization or scientific acceptance."""

    def test_chapter__keeps_methods_and_record_predicates_explicit(
        self, repository_root: Path
    ) -> None:
        root = repository_root / "calculations/Si/bulk/protocol"
        name = "native-shell-refitting-methods-and-frozen-controls"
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
            "not selection by smaller objective",
            "without requiring optimizer success",
            "unoptimized literal controls",
            "exact score ties retain earlier input order",
            "not a derivative test at every support",
            "printed values are not the complete machine-readable parameters",
            "Confirmation402 values remain unopened",
        ]:
            assert phrase in words
        assert r"\includegraphics" not in text and "% FROZEN_VECTOR_TABLE" not in text

    def test_source_inventory__preserves_originals_without_reexecution(
        self, repository_root: Path
    ) -> None:
        value: JsonValue = json.loads(
            (
                repository_root
                / "calculations/Si/bulk/protocol"
                / "shell-refitting-methods-chapter-sources.json"
            ).read_bytes()
        )
        assert type(value) is dict
        for key in [
            "numerical_replay",
            "refitting_performed",
            "gradient_check_reexecuted",
            "witness_selection_reexecuted",
            "plot_regeneration",
            "formal_repo_access",
            "formal_changes",
            "confirmation_values_accessed",
            "new_gate_acceptance",
        ]:
            assert value[key] is False
        sources = value["sources"]
        assert type(sources) is list and len(sources) == 16
        for row in sources:
            assert type(row) is dict
            relative = row["path"]
            assert type(relative) is str
            data = (repository_root / relative).read_bytes()
            assert len(data) == row["bytes"]
            assert hashlib.sha256(data).hexdigest() == row["sha256"]
        assert value["reported_populations"] == {
            "producer_success_or_literal_start": 581,
            "surface_success_flag": 444,
            "raster_active_records": 414,
            "reported_lower_active_records": 50,
            "reported_upper_active_records": 35,
        }

    def test_tables__transcribes_all_radii_and_saved_vector_decimals(
        self, repository_root: Path
    ) -> None:
        root = repository_root / "calculations/Si/bulk"
        text = (
            root
            / "protocol/chapters"
            / "native-shell-refitting-methods-and-frozen-controls.tex"
        ).read_text()
        design: JsonValue = json.loads(
            (
                root
                / "analysis/c6-b20-w21-spatial-truncation-design"
                / "truncation-design.json"
            ).read_bytes()
        )
        assert type(design) is dict
        family = design["truncation_family"]
        assert type(family) is dict
        shells = family["shells"]
        assert type(shells) is list and len(shells) == 18
        for shell in shells:
            assert type(shell) is dict
            radius = shell["display_radius_angstrom"]
            assert type(radius) in (int, float)
            line = (
                f"{shell['shell_id']} & {radius:.9f} & "
                f"{shell['shell_representative_count']} & "
                f"{shell['included_representative_count']}"
            )
            assert line in text
        request: JsonValue = json.loads(
            (
                root
                / "analysis/c6-b20-w21-wannier-only-fidelity-ladder"
                / "request-v2.json"
            ).read_bytes()
        )
        assert type(request) is dict
        witnesses = request["frozen_witnesses"]
        assert type(witnesses) is list and len(witnesses) == 3
        vectors: list[list[JsonValue]] = []
        for witness in witnesses:
            assert type(witness) is dict
            alpha = witness["alpha"]
            assert type(alpha) is list
            vectors.append(alpha)
        assert [len(v) for v in vectors] == [6, 11, 17]
        for index in range(17):
            cells = [repr(v[index]) if index < len(v) else "--" for v in vectors]
            assert str(index) + " & " + " & ".join(cells) in text

    def test_crosswalk__closes_only_the_completed_method_inventory(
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
        for key in ["P23", "P29", "P30", "P50"]:
            assert index[key]["status"] == "COVERED"
        assert index["P24"]["status"] == "COVERED"
        findings = {r["id"]: r for r in gaps if type(r) is dict}
        assert findings["G06"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G07"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G08"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G10"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G11"]["finding_disposition"] == "MUST_FIX"
        history = value["coverage_followups"]
        assert type(history) is list and len(history) == 13
        last = history[7]
        assert type(last) is dict and last["resolved_documentation_gap"] == "G06"
