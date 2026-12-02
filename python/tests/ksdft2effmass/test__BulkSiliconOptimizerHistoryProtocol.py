"""Bind the localization narrative to saved outcomes, without numerical replay."""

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


class TestBulkSiliconOptimizerHistoryProtocol:
    """Preserve convergence failures and prospective decision chronology."""

    def test_chapter__keeps_six_sections_and_separate_acceptance_statuses(
        self, repository_root: Path
    ) -> None:
        bulk = repository_root / "calculations/Si/bulk"
        text = (
            bulk / "protocol/chapters/optimizer-trajectories-and-decision-history.tex"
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
            r"\input{chapters/optimizer-trajectories-and-decision-history}"
        ) == 1
        words = " ".join(text.split())
        for phrase in [
            "not a one-variable causal test",
            "Eight conduction-frozen diagnostics",
            "prepared but never executed",
            "superseded an unexecuted hybrid preflight",
            "No-calculator reverification",
            "This gate is neither of the optimizer tolerances",
            "not an ordered certificate of physical fidelity",
            "not an infeasibility proof",
            "unobserved 402-point confirmation values remain unopened",
        ]:
            assert phrase in words
        assert r"\cite{AiiDAWannier90Workflows310}" in text
        assert (
            "@misc{AiiDAWannier90Workflows310,"
            in (bulk / "technical-report/references.bib").read_text()
        )

    def test_source_inventory__authenticates_all_forty_six_original_files(
        self, repository_root: Path
    ) -> None:
        path = (
            repository_root
            / "calculations/Si/bulk/protocol/optimizer-history-chapter-sources.json"
        )
        value: JsonValue = json.loads(path.read_bytes())
        assert type(value) is dict
        for field in ["numerical_replay", "source_changes", "policy_changes"]:
            assert value[field] is False
        sources = value["sources"]
        assert type(sources) is list and len(sources) == 46
        for row in sources:
            assert type(row) is dict
            relative = row["path"]
            assert type(relative) is str
            data = (repository_root / relative).read_bytes()
            assert len(data) == row["bytes"]
            assert hashlib.sha256(data).hexdigest() == row["sha256"]

    def test_saved_campaigns_and_trajectory__keep_the_blocked_ladder_and_plateau(
        self, repository_root: Path
    ) -> None:
        bulk = repository_root / "calculations/Si/bulk"
        inventory: JsonValue = json.loads(
            (bulk / "protocol/optimizer-history-chapter-sources.json").read_bytes()
        )
        assert type(inventory) is dict
        campaigns = inventory["campaigns"]
        assert type(campaigns) is dict
        assert set(campaigns) == {
            "baseline",
            "iter1000",
            "guiding",
            "trial",
            "fixed",
            "reset",
            "long-cg",
            "long-budget",
        }
        for role, path in campaigns.items():
            assert type(path) is str
            record: JsonValue = json.loads((repository_root / path).read_bytes())
            assert type(record) is dict
            native, convergence = record["native_execution"], record["convergence"]
            assert type(native) is dict and type(convergence) is dict
            assert native["returncode"] == 0
            assert native["native_completion_observed"] is True
            assert convergence["disentanglement_converged"] is True
            assert convergence["last_disentanglement_iteration"] == 531
            assert convergence["wannierisation_converged"] is False
            assert convergence["wannierisation_tolerance_angstrom_squared"] == 1e-10
            assert convergence["last_wannierisation_iteration"] == (
                500 if role == "baseline" else 4000 if role == "long-budget" else 1000
            )
        path = campaigns["long-budget"]
        assert type(path) is str
        trajectory: JsonValue = json.loads(
            (repository_root / path).with_name("trajectory-analysis.json").read_bytes()
        )
        assert type(trajectory) is dict
        assert trajectory["iteration_count"] == 4000
        assert trajectory["last_such_late_excursion_iteration"] == 3934
        assert (
            trajectory[
                "late_excursion_count_after_iteration_1000_above_0_05_angstrom_squared"
            ]
            == 277
        )
        assert (
            trajectory[
                "three_iteration_window_count_below_aiida_moderate_two_atom_threshold"
            ]
            == 5
        )
        assert (
            trajectory[
                "three_iteration_window_count_below_aiida_precise_two_atom_threshold"
            ]
            == 0
        )
        window = trajectory["best_three_iteration_window"]
        assert type(window) is dict
        assert window["start"] == 1413 and window["maximum"] == 5.02e-8
        blocks = trajectory["thousand_iteration_blocks"]
        assert type(blocks) is list and len(blocks) == 4
        text = (
            bulk / "protocol/chapters/optimizer-trajectories-and-decision-history.tex"
        ).read_text()
        for block in blocks:
            assert type(block) is dict
            net = block["net_spread_change_angstrom_squared"]
            assert type(net) is float
            assert format(net, "+.5f") in text
