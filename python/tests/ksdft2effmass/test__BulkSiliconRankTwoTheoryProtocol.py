"""Check the theory narrative, source identities and non-execution limits."""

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


class TestBulkSiliconRankTwoTheoryProtocol:
    """Composition checks do not certify mathematical or numerical results."""

    def test_chapter__keeps_six_sections_and_distinct_evidence_classes(
        self, repository_root: Path
    ) -> None:
        root = repository_root / "calculations/Si/bulk/protocol"
        text = (root / "chapters/rank-two-compatibility-geometry.tex").read_text()
        assert re.findall(r"\\section\{([^}]+)\}", text) == [
            "Abstract",
            "Introduction",
            "Theory",
            "Methodology",
            "Data and Results",
            "Discussion",
        ]
        assert all(ord(char) >= 32 or char in "\n\r\t" for char in text)
        assert (root / "protocol.tex").read_text().count(
            r"\input{chapters/rank-two-compatibility-geometry}"
        ) == 1
        words = " ".join(text.split())
        for phrase in [
            "not the every-retained-dimension existence theorem",
            "not the controlled dispersive four-state calculation",
            "not a fitted quadratic or a continuum guarantee",
            "no figure was regenerated",
            "no scientific gate is closed",
            "402-point values remain unopened",
        ]:
            assert phrase in words

    def test_premises__separates_infima_clipping_and_continuum_correlations(
        self, repository_root: Path
    ) -> None:
        path = (
            repository_root
            / "calculations/Si/bulk/protocol/chapters"
            / "rank-two-compatibility-geometry.tex"
        )
        text = path.read_text()
        words = " ".join(text.split())
        for phrase in [
            "not an attained minimum",
            "No boundary value is silently admitted",
            "angle is nonunique",
            "If $r_o^2<0$",
            "not an exact decision for the clipped sets",
            "not the scaled disk metric",
            "must not be replaced by the continuum Bessel value",
            "matrix carrier still has two states",
            "a general Hermitian",
            "A numerical degeneracy cutoff is an implementation convention",
        ]:
            assert phrase in words
        for label in [
            "r2-family",
            "r2-loss-definitions",
            "r2-correlation",
            "r2-quadratics",
            "r2-harmonic-maximum",
            "r2-admissible-sets",
            "r2-contained-ellipses",
            "r2-bessel-thresholds",
            "r2-residual-locality",
        ]:
            assert text.count(r"\label{eq:" + label + "}") == 1
        assert r"\inf_{s,\lambda>0,\phi}" in text
        assert r"\frac{1}{2E_{\rm ref}^2}\sum_{R\ne0}" in text

    def test_inventory__authenticates_original_sources_and_the_design_panel(
        self, repository_root: Path
    ) -> None:
        root = repository_root / "calculations/Si/bulk/protocol"
        value: JsonValue = json.loads(
            (root / "rank-two-theory-chapter-sources.json").read_bytes()
        )
        assert type(value) is dict
        for key in [
            "numerical_replay",
            "plot_regeneration",
            "formal_source_changes",
            "new_lean_build",
            "new_gate_acceptance",
        ]:
            assert value[key] is False
        sources = value["sources"]
        assert type(sources) is list and len(sources) == 7
        for row in sources:
            assert type(row) is dict
            relative = row["path"]
            assert type(relative) is str
            data = (repository_root / relative).read_bytes()
            assert len(data) == row["bytes"]
            assert hashlib.sha256(data).hexdigest() == row["sha256"]
        text = (root / "chapters/rank-two-compatibility-geometry.tex").read_text()
        figures = re.findall(r"\\includegraphics(?:\[[\s\S]*?\])?\s*\{([^}]+)\}", text)
        assert len(figures) == 1
        assert (root / figures[0]).is_file()
        assert "storyboard/01-analytic-benchmark.pdf" in figures[0]
        assert "storyboard remains a design surface" in " ".join(text.split())

    def test_crosswalk__keeps_theory_distinct_from_benchmark_and_acceptance(
        self, repository_root: Path
    ) -> None:
        path = (
            repository_root
            / "calculations/Si/bulk/protocol"
            / "icmsep-coverage-crosswalk.json"
        )
        value: JsonValue = json.loads(path.read_bytes())
        assert type(value) is dict
        assert value["review_outcome"] == "CHANGES_REQUIRED"
        units, gaps = value["units"], value["gaps"]
        history = value["coverage_followups"]
        assert type(units) is list and type(gaps) is list and type(history) is list
        index = {row["id"]: row for row in units if type(row) is dict}
        for key in [
            "P10",
            "P11",
            "P12",
            "P13",
            "P14",
            "P48",
            "S15",
            "S16",
            "S17",
            "S18",
            "S35",
        ]:
            assert index[key]["status"] == "COVERED"
        assert index["P15"]["status"] == "COVERED"
        assert index["S13"]["status"] == "COVERED"
        assert index["P15"]["chapter_targets"] != index["P10"]["chapter_targets"]
        findings = {row["id"]: row for row in gaps if type(row) is dict}
        assert findings["G02"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G03"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G01"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G09"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G05"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G06"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G07"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G08"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G10"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G11"]["finding_disposition"] == "MUST_FIX"
        assert len(history) == 13
        last = history[-1]
        assert type(last) is dict
        assert last["formal_changes"] is False and last["numerical_replay"] is False
