"""Keep parent/source protocol prose tied to distinct historical contexts."""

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


class TestBulkSiliconParentSourceProtocol:
    """Software checks do not establish production convergence or adequacy."""

    def test_chapter__separates_historical_and_production_qualification(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        text = (
            protocol / "chapters/parent-model-and-source-qualification.tex"
        ).read_text()
        master = (protocol / "protocol.tex").read_text()
        assert re.findall(r"\\section\{([^}]+)\}", text) == [
            "Abstract",
            "Introduction",
            "Theory",
            "Methodology",
            "Data and Results",
            "Discussion",
        ]
        assert (
            master.count(r"\input{chapters/parent-model-and-source-qualification}") == 1
        )
        assert (
            master.index("chapters/study-location-and-computational-environment")
            < master.index("chapters/parent-model-and-source-qualification")
            < master.index("chapters/gauge-alignment-and-locality")
        )
        words = " ".join(text.split())
        for item in [
            "48/192",
            "42/336",
            "shifted",
            "Gamma-centered",
            "PseudoDojo ONCVPSP v0.5 PBE",
            "v0.4 PBE fully relativistic",
            "does not establish",
            "402-point",
            "rank-nine failures",
        ]:
            assert item in words
        assert "historical; that comparison is now saved and negative" in words

    def test_c6_gap__quotes_its_own_result_not_the_earlier_candidate(
        self, repository_root: Path
    ) -> None:
        bulk = repository_root / "calculations/Si/bulk"
        text = (
            bulk / "protocol/chapters/parent-model-and-source-qualification.tex"
        ).read_text()
        data: JsonValue = json.loads(
            (
                bulk
                / "evaluation/development-parent-comparison/development-result.json"
            ).read_bytes()
        )
        assert type(data) is dict
        gap, summary = data["indirect_gap"], data["gate_summary"]
        assert type(gap) is dict and type(summary) is dict
        for key in ["candidate_indirect_gap_ev", "parent_indirect_gap_ev"]:
            value = gap[key]
            assert type(value) is float
            assert "$" + f"{value:.5f}" + "$~eV" in text
        relative = gap["absolute_relative_error"]
        assert type(relative) is float
        assert "$" + f"{100 * relative:.2f}" + r"\%$" in text
        assert "$0.52261$~eV" in text and "$14.50\\%$" in text
        assert summary["all_valley_locations_passed"] is True
        assert summary["indirect_gap_passed"] is False
        assert summary["all_effective_masses_passed"] is False
        assert summary["operational_reduction_gate"] is False

    def test_all_twelve_sources_and_parent_figure__keep_their_bytes(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        record: JsonValue = json.loads(
            (protocol / "parent-source-chapter-sources.json").read_bytes()
        )
        assert type(record) is dict
        assert record["source_changes"] is False
        assert record["calculator_execution"] is False
        assert record["validation_402_values_opened"] is False
        rows = record["sources"]
        assert type(rows) is list and len(rows) == 12
        for row in rows:
            assert type(row) is dict
            path = row["path"]
            assert type(path) is str
            payload = (repository_root / path).read_bytes()
            assert len(payload) == row["bytes"]
            assert hashlib.sha256(payload).hexdigest() == row["sha256"]
        text = (
            protocol / "chapters/parent-model-and-source-qualification.tex"
        ).read_text()
        figures = re.findall(r"\\includegraphics\[[^\]]*\]\{([^}]+)\}", text)
        assert len(figures) == 1 and (protocol / figures[0]).is_file()
        assert "inherited SCF QEXSD" in text
        assert "not replacements for the optimized gap records" in " ".join(
            text.split()
        )
