"""Trace the joint-decision narrative without numerical or confirmation replay."""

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


class TestBulkSiliconJointDecisionProtocol:
    """Keep parent-oracle labels, witnesses and unresolved intervals distinct."""

    def test_chapter__preserves_six_sections_two_figures_and_nonclaims(
        self, repository_root: Path
    ) -> None:
        bulk = repository_root / "calculations/Si/bulk"
        text = (
            bulk / "protocol/chapters/joint-decisions-and-residual-attribution.tex"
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
            r"\input{chapters/joint-decisions-and-residual-attribution}"
        ) == 1
        figures = re.findall(r"\\includegraphics\[[^]]*\]\{([^}]+)\}", text)
        assert len(figures) == 2
        for path in figures:
            assert (bulk / "protocol" / path).is_file()
        words = " ".join(text.split())
        for phrase in [
            "does not exhibit a common witness",
            "not prospectively adopted acceptance thresholds",
            "not maximum spectral norm",
            "An injective eigenvalue match does not supply",
            "corrected record changes no spectrum",
            "no admitted interval-frontier memberships",
            "402-point values remain unopened",
            "not independently numerically reconstructed",
        ]:
            assert phrase in words

    def test_bound_sources__retain_all_twenty_eight_originals(
        self, repository_root: Path
    ) -> None:
        path = (
            repository_root
            / "calculations/Si/bulk/protocol/joint-decision-chapter-sources.json"
        )
        value: JsonValue = json.loads(path.read_bytes())
        assert type(value) is dict
        for field in [
            "numerical_replay",
            "source_changes",
            "confirmation_values_accessed",
        ]:
            assert value[field] is False
        sources = value["sources"]
        assert type(sources) is list and len(sources) == 28
        for row in sources:
            assert type(row) is dict
            relative = row["path"]
            assert type(relative) is str
            data = (repository_root / relative).read_bytes()
            assert len(data) == row["bytes"]
            assert hashlib.sha256(data).hexdigest() == row["sha256"]

    def test_saved_decisions__preserve_numerical_values_and_unresolved_synthesis(
        self, repository_root: Path
    ) -> None:
        bulk = repository_root / "calculations/Si/bulk"
        parent = bulk / "evaluation/development-parent-comparison"
        corrected: JsonValue = json.loads(
            (parent / "development-result.json").read_bytes()
        )
        initial: JsonValue = json.loads(
            (
                parent / "development-result-initial-linear-gate-disposition.json"
            ).read_bytes()
        )
        assert type(corrected) is dict and type(initial) is dict
        for key in ["indirect_gap", "valleys", "spectral_residuals"]:
            assert corrected[key] == initial[key]
        gate = corrected["gate_summary"]
        assert type(gate) is dict
        assert gate["all_valley_locations_passed"] is True
        assert gate["indirect_gap_passed"] is False
        assert gate["all_effective_masses_passed"] is False
        assert gate["operational_reduction_gate"] is False
        assert gate["controlled_reduction_source_eligibility_changed"] is False
        disposition: JsonValue = json.loads(
            (
                bulk
                / "analysis/c6-b20-w21-spatial-truncation-disposition"
                / "spatial-truncation-disposition.json"
            ).read_bytes()
        )
        assert type(disposition) is dict
        selected = disposition["disposition"]
        assert type(selected) is dict
        assert selected["selected_shell_id"] == "H-shell-17"
        assert selected["selected_representative_count"] == 383
        assert selected["H_T_equals_H_W"] is True
        versions: list[dict[str, JsonValue]] = []
        for version in ["v1", "v2"]:
            value: JsonValue = json.loads(
                (
                    bulk
                    / "analysis/c6-b20-w21-hopping-pareto-synthesis/executions"
                    / ("identity-gap-" + version)
                    / "hopping-pareto-synthesis-result.json"
                ).read_bytes()
            )
            assert type(value) is dict
            assert value["disposition"] == "UNRESOLVED_DEVELOPMENT_EVALUATION"
            assert value["metrics_input"] is None
            candidates, frontiers = value["candidate_records"], value["frontiers"]
            assert type(candidates) is list and len(candidates) == 18
            assert type(frontiers) is dict and len(frontiers) == 10
            for entries in frontiers.values():
                assert type(entries) is list and len(entries) == 18
                for entry in entries:
                    assert type(entry) is dict
                    assert entry["disposition"] == "UNRESOLVED_CHANNEL_METRIC"
            boundary = value["confirmation_402_boundary"]
            assert (
                type(boundary) is dict and boundary["parent_values_consumed"] is False
            )
            overlay = value["development_408_parent_overlay"]
            assert (
                type(overlay) is dict
                and overlay["consumed_for_frontier_membership"] is False
            )
            versions.append(
                {key: item for key, item in value.items() if key != "implementation"}
            )
        assert versions[0] == versions[1]
