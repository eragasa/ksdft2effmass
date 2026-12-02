"""Check the chapter's saved evidence and failure chronology, without replay."""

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


class TestBulkSiliconRetainedSpaceProtocol:
    """Keep verified rank failure separate from an admitted common-space map."""

    def test_chapter__keeps_six_sections_and_scientific_boundaries(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        text = (
            protocol / "chapters/retained-space-bridge-and-rank-failure.tex"
        ).read_text()
        assert re.findall(r"\\section\{([^}]+)\}", text) == [
            "Abstract",
            "Introduction",
            "Theory",
            "Methodology",
            "Data and Results",
            "Discussion",
        ]
        master = (protocol / "protocol.tex").read_text()
        assert (
            master.count(r"\input{chapters/retained-space-bridge-and-rank-failure}")
            == 1
        )
        words = " ".join(text.split())
        for phrase in [
            "do not insert a second $S$ factor",
            "not an off-mesh physical embedding",
            "does not replace the frozen raw gate",
            "Run 001 was not retrospectively marked passed",
            "correlated with zero mismatches",
            "no arithmetic escalation",
            "not a third reconstruction",
            "sampled window extension is not adopted",
        ]:
            assert phrase in words
        assert "no confirmation values are opened here" in words
        assert "CSD0, CSD1, CSD1-V, CSD2, human CSD3" in words

    def test_source_bindings__preserve_all_twenty_five_originals(
        self, repository_root: Path
    ) -> None:
        path = (
            repository_root
            / "calculations/Si/bulk/protocol/retained-space-chapter-sources.json"
        )
        inventory: JsonValue = json.loads(path.read_bytes())
        assert type(inventory) is dict
        for field in ["numerical_replay", "source_changes", "remedy_selected"]:
            assert inventory[field] is False
        sources = inventory["sources"]
        assert type(sources) is list and len(sources) == 25
        for row in sources:
            assert type(row) is dict
            rel = row["path"]
            assert type(rel) is str
            data = (repository_root / rel).read_bytes()
            assert len(data) == row["bytes"]
            assert hashlib.sha256(data).hexdigest() == row["sha256"]

    def test_saved_results__retain_complete_rank_field_and_separate_correlation(
        self, repository_root: Path
    ) -> None:
        bulk = repository_root / "calculations/Si/bulk"
        root = bulk / "reduction/common-space"
        producer: JsonValue = json.loads(
            (root / "rank-diagnosis/executions/csd1-run-001/result.json").read_bytes()
        )
        assert type(producer) is dict
        assert (
            producer["scientific_disposition"]
            == "blocked-orbital-alignment-rank-deficient-no-fit"
        )
        diagnosis = producer["CSD1"]
        assert type(diagnosis) is dict
        assert (
            diagnosis["singular_value_native_uncertainty_bound"] == 5.890206739032098e-7
        )
        field = diagnosis["complete_kpoint_diagnostics"]
        assert type(field) is list and len(field) == 216
        counts: dict[int, int] = {}
        for point in field:
            assert type(point) is dict
            rank = point["resolved_rank_at_native_bound"]
            assert type(rank) is int
            counts[rank] = counts.get(rank, 0) + 1
        assert counts == {9: 2, 10: 214}
        runs = root / "independent-verification/executions"
        first = (runs / "csd1v-run-001/independent-verification.json").read_bytes()
        second = (runs / "csd1v-run-002/independent-verification.json").read_bytes()
        assert first == second
        independent: JsonValue = json.loads(second)
        assert type(independent) is dict
        assert independent["deficient_indices"] == [0, 12]
        assert (
            independent["outcome"] == "independent-result-complete-pending-comparison"
        )
        correlation: JsonValue = json.loads(
            (runs / "csd1v-run-002/producer-correlation.json").read_bytes()
        )
        assert type(correlation) is dict
        assert correlation["mismatches"] == []
        assert (
            correlation["outcome"]
            == "rank-diagnosis-correlated-under-declared-contract"
        )
        assert (
            "producer request state space differs"
            in (runs / "csd1v-run-001/execution.log").read_text()
        )
        assert (
            "FileExistsError"
            in (runs / "csd1v-run-002/rejected-repeat.log").read_text()
        )
        text = (
            bulk / "protocol/chapters/retained-space-bridge-and-rank-failure.tex"
        ).read_text()
        for value in [
            "5.362000386100462",
            "5.3610157578429355",
            "2.0186562353866025",
            "2.0186562342078259",
            "21.257167314276",
            "21.418602714893",
            "21.3378850145845",
        ]:
            assert value in text
