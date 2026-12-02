"""Check retained evaluation methods without running numerical producers."""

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


class TestBulkSiliconFidelityEvaluationProtocol:
    """Evaluation coverage does not close the broader refitting inventory."""

    def test_chapter__states_scientific_and_implementation_limits(
        self, repository_root: Path
    ) -> None:
        root = repository_root / "calculations/Si/bulk/protocol"
        name = "silicon-fidelity-and-band-edge-evaluation-procedures"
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
            "not a universal success-only admission gate",
            "without an explicit singular-value rejection gate",
            "before final Hermitian projection",
            "six coefficient matrices once",
            "Ratios are quoted as reported",
            "not DFT-parent or experimental errors",
            "Unobserved402 remains excluded",
            "broader G06 inventory is not closed",
        ]:
            assert phrase in words
        assert r"\includegraphics" not in text

    def test_sources__authenticates_records_without_replay_or_refit(
        self, repository_root: Path
    ) -> None:
        value: JsonValue = json.loads(
            (
                repository_root
                / "calculations/Si/bulk/protocol"
                / "fidelity-evaluation-procedures-chapter-sources.json"
            ).read_bytes()
        )
        assert type(value) is dict
        for key in [
            "numerical_replay",
            "plot_regeneration",
            "formal_repo_access",
            "formal_changes",
            "confirmation_values_accessed",
            "refitting_performed",
            "new_gate_acceptance",
        ]:
            assert value[key] is False
        sources = value["sources"]
        assert type(sources) is list and len(sources) == 19
        for row in sources:
            assert type(row) is dict
            relative = row["path"]
            assert type(relative) is str
            data = (repository_root / relative).read_bytes()
            assert len(data) == row["bytes"]
            assert hashlib.sha256(data).hexdigest() == row["sha256"]

    def test_controls__keeps_scalar_branch_and_matrix_fit_inventories_separate(
        self, repository_root: Path
    ) -> None:
        value: JsonValue = json.loads(
            (
                repository_root
                / "calculations/Si/bulk/protocol"
                / "fidelity-evaluation-procedures-chapter-sources.json"
            ).read_bytes()
        )
        assert type(value) is dict
        controls = value["retained_controls"]
        assert type(controls) is dict
        assert controls["dense_meshes"] == [12, 20, 32]
        assert controls["valley_band_index_zero_based"] == 4
        assert controls["curvature_steps_inverse_angstrom"] == [
            0.001,
            0.002,
            0.005,
            0.01,
        ]
        assert controls["primary_step_inverse_angstrom"] == 0.002
        assert controls["search_box_half_width_inverse_angstrom"] == 0.12
        assert controls["maxiter"] == 240
        assert controls["ftol"] == 1e-14 and controls["gtol"] == 1e-10
        assert controls["multiband_ray_count"] == 13
        assert controls["multiband_positive_radii"] == 4
        assert controls["even_matrix_observations_per_window"] == 52
        request: JsonValue = json.loads(
            (
                repository_root
                / "calculations/Si/bulk/evaluation/source-relative-band-edge"
                / "request.json"
            ).read_bytes()
        )
        assert type(request) is dict
        branch = request["valence_analysis"]
        assert type(branch) is dict and branch["points_per_positive_ray"] == 5
        limits = value["observed_implementation_limits"]
        assert type(limits) is list and len(limits) == 4

    def test_crosswalk__preserves_evaluation_followup_and_current_disposition(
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
        for key in ["P25", "P33", "P52", "S25"]:
            assert index[key]["status"] == "COVERED"
        assert index["P50"]["status"] == "COVERED"
        assert index["P24"]["status"] == "COVERED"
        findings = {r["id"]: r for r in gaps if type(r) is dict}
        assert findings["G06"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G07"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G08"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G10"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G11"]["finding_disposition"] == "MUST_FIX"
        history = value["coverage_followups"]
        assert type(history) is list and len(history) == 13
        last = history[6]
        assert type(last) is dict
        assert last["partially_addressed_documentation_gap"] == "G06"
