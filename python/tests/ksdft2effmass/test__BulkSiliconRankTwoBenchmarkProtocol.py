"""Check documentation of saved numerical evidence without replaying it."""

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


class TestBulkSiliconRankTwoBenchmarkProtocol:
    """Byte/composition checks do not independently reconstruct the benchmark."""

    def test_chapter__composes_six_sections_and_nine_existing_figures(
        self, repository_root: Path
    ) -> None:
        root = repository_root / "calculations/Si/bulk/protocol"
        text = (root / "chapters/dispersive-rank-two-benchmark.tex").read_text()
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
            r"\input{chapters/dispersive-rank-two-benchmark}"
        ) == 1
        figures = re.findall(r"\\includegraphics(?:\[[\s\S]*?\])?\s*\{([^}]+)\}", text)
        assert len(figures) == 9 and len(set(figures)) == 9
        assert sum("analysis/development" in p for p in figures) == 7
        assert sum("direct-embedded-rank2-controlled-v2" in p for p in figures) == 2
        assert all((root / path).is_file() for path in figures)

    def test_limits__keeps_operands_scope_and_failed_outcomes_explicit(
        self, repository_root: Path
    ) -> None:
        text = (
            repository_root
            / "calculations/Si/bulk/protocol/chapters"
            / "dispersive-rank-two-benchmark.tex"
        ).read_text()
        words = " ".join(text.split())
        for phrase in [
            "not deletion of two fixed cell orbitals",
            "not a new four-state eigensolve",
            "norms and ordered-spectrum errors are not algebraically additive",
            "does not authenticate a separate",
            "source-description mismatch is disclosed",
            "byte-identical calculation JSON",
            "561 scale-one rows",
            "2,244 rows do not",
            "outcome is unresolved",
            "No disjoint validation retained",
            "there are no v1 figures",
            "402-point silicon values remain unopened",
        ]:
            assert phrase in words
        assert r"\label{eq:benchmark-offnode}" in text
        assert "direct-v2" in words and "unsealed" in words

    def test_source_bindings__preserves_inputs_and_distinct_attempts(
        self, repository_root: Path
    ) -> None:
        path = (
            repository_root
            / "calculations/Si/bulk/protocol"
            / "rank-two-benchmark-chapter-sources.json"
        )
        value: JsonValue = json.loads(path.read_bytes())
        assert type(value) is dict
        for key in [
            "numerical_replay",
            "plot_regeneration",
            "formal_changes",
            "new_gate_acceptance",
            "verification_reexecuted",
        ]:
            assert value[key] is False
        sources, figures = value["sources"], value["figures"]
        assert type(sources) is list and len(sources) == 53
        assert type(figures) is list and len(figures) == 9
        results: list[str] = []
        verifications: list[str] = []
        for row in sources:
            assert type(row) is dict
            relative = row["path"]
            assert type(relative) is str
            data = (repository_root / relative).read_bytes()
            assert len(data) == row["bytes"]
            assert hashlib.sha256(data).hexdigest() == row["sha256"]
            if relative.endswith("/results/calculation.json"):
                digest = row["sha256"]
                assert type(digest) is str
                results.append(digest)
            if relative.endswith("/verification/verification.json"):
                digest = row["sha256"]
                assert type(digest) is str
                verifications.append(digest)
        assert len(results) == 2 and len(set(results)) == 1
        assert results[0] == (
            "29c1a2bdd7ec85b721cb9c9248ba0961cd1472278cf79a33f641eaa9e657dd01"
        )
        assert len(verifications) == 2 and len(set(verifications)) == 2

    def test_crosswalk__resolves_documentation_not_numerical_acceptance(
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
        assert value["review_outcome"] == "CHANGES_REQUIRED"
        gaps, units, history = (
            value["gaps"],
            value["units"],
            value["coverage_followups"],
        )
        assert type(gaps) is list and type(units) is list and type(history) is list
        findings = {r["id"]: r for r in gaps if type(r) is dict}
        assert findings["G03"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G01"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G09"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G05"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G06"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G07"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G08"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G10"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G11"]["finding_disposition"] == "MUST_FIX"
        index = {r["id"]: r for r in units if type(r) is dict}
        assert index["P15"]["status"] == "COVERED"
        assert index["S36"]["status"] == "COVERED"
        assert index["S09"]["status"] == "COVERED"
        assert index["S32"]["status"] == "COVERED"
        assert len(history) == 13
        last = history[-1]
        assert type(last) is dict
        assert last["formal_changes"] is False and last["numerical_replay"] is False
