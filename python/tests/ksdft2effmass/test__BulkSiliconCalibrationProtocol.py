"""Check the calibration narrative and preserved finite-problem evidence."""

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


class TestBulkSiliconCalibrationProtocol:
    """Documentation verification is not a numerical calibration replay."""

    def test_chapter__keeps_six_sections_and_distinct_limit_channels(
        self, repository_root: Path
    ) -> None:
        root = repository_root / "calculations/Si/bulk/protocol"
        text = (
            root / "chapters/finite-representation-piab-qho-calibration.tex"
        ).read_text()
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
            r"\input{chapters/finite-representation-piab-qho-calibration}"
        ) == 1
        words = " ".join(text.split())
        for phrase in [
            "eight interior coordinates mean $d=8$, $N=10$",
            "Modewise convergence is not uniform accuracy",
            "dispersion residual, not projection leakage",
            "same-grid ratio",
            "pseudoinverse, dropped state or rank repair",
            "does not remove that change of domain",
            "not another stage retroactively added",
            "not transferred numerical evidence",
            "402-point values remain unopened",
        ]:
            assert phrase in words

    def test_sources__authenticates_original_reports_executions_and_figures(
        self, repository_root: Path
    ) -> None:
        value: JsonValue = json.loads(
            (
                repository_root
                / "calculations/Si/bulk/protocol"
                / "piab-qho-calibration-chapter-sources.json"
            ).read_bytes()
        )
        assert type(value) is dict
        for key in [
            "numerical_replay",
            "plot_regeneration",
            "formal_changes",
            "verification_reexecuted",
            "new_gate_acceptance",
        ]:
            assert value[key] is False
        sources, figures = value["sources"], value["figures"]
        assert type(sources) is list and len(sources) == 34
        assert type(figures) is list and len(figures) == 11
        for row in sources:
            assert type(row) is dict
            relative = row["path"]
            assert type(relative) is str
            data = (repository_root / relative).read_bytes()
            assert len(data) == row["bytes"]
            assert hashlib.sha256(data).hexdigest() == row["sha256"]
        for row in figures:
            assert type(row) is dict
            relative = row["path"]
            assert type(relative) is str
            figure = repository_root / relative
            manifest: JsonValue = json.loads(
                (figure.parent / "rendering.json").read_bytes()
            )
            assert type(manifest) is dict
            entries = manifest["figures"]
            assert type(entries) is dict
            entry = entries[figure.name]
            assert type(entry) is dict
            assert entry["sha256"] == row["sha256"]

    def test_figure_inventory__reuses_eight_box_and_three_oscillator_images(
        self, repository_root: Path
    ) -> None:
        root = repository_root / "calculations/Si/bulk/protocol"
        text = (
            root / "chapters/finite-representation-piab-qho-calibration.tex"
        ).read_text()
        paths = re.findall(r"\\includegraphics(?:\[[\s\S]*?\])?\s*\{([^}]+)\}", text)
        assert len(paths) == len(set(paths)) == 11
        assert sum("piab1d/executions/direct-core-n8-m3" in p for p in paths) == 8
        assert sum("qho1d/executions/" in p for p in paths) == 3
        assert all((root / p).is_file() for p in paths)
        assert "which remains unsealed" in text

    def test_crosswalk__resolves_calibration_without_scientific_acceptance(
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
        for key in ["P04", "S03", "S04"]:
            assert index[key]["status"] == "COVERED"
        assert index["S09"]["status"] == "COVERED"
        assert index["S32"]["status"] == "COVERED"
        findings = {r["id"]: r for r in gaps if type(r) is dict}
        assert findings["G01"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G09"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G05"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G06"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G07"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G08"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G10"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G11"]["finding_disposition"] == "MUST_FIX"
        history = value["coverage_followups"]
        assert type(history) is list and len(history) == 13
        last = history[-1]
        assert type(last) is dict
        assert last["formal_changes"] is False and last["numerical_replay"] is False
