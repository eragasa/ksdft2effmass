"""Verify the existing-proof narrative and its non-execution boundaries."""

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


class TestBulkSiliconFiniteRankProofProtocol:
    """Documentation checks are not a Lean build or mathematical certification."""

    def test_chapter__composes_six_sections_for_an_existing_proof(
        self, repository_root: Path
    ) -> None:
        root = repository_root / "calculations/Si/bulk/protocol"
        text = (root / "chapters/finite-rank-gauge-locality-separation.tex").read_text()
        assert re.findall(r"\\section\{([^}]+)\}", text) == [
            "Abstract",
            "Introduction",
            "Theory",
            "Methodology",
            "Data and Results",
            "Discussion",
        ]
        assert (root / "protocol.tex").read_text().count(
            r"\input{chapters/finite-rank-gauge-locality-separation}"
        ) == 1
        words = " ".join(text.split())
        for phrase in [
            "Retained dimension is not algebraic matrix rank",
            "with one common two-point witness",
            "not three unrelated existence witnesses",
            "No Formal file was edited and no Lean command was run",
            "not a uniform dimension-independent lower bound",
            "not a certificate of ordered numerical eigensolver output",
            "or open the 402-point values",
            "The proof already existed",
        ]:
            assert phrase in words

    def test_conventions__declares_finite_transform_power_and_parent_premises(
        self, repository_root: Path
    ) -> None:
        path = (
            repository_root
            / "calculations/Si/bulk/protocol/chapters"
            / "finite-rank-gauge-locality-separation.tex"
        )
        text = path.read_text()
        assert all(ord(char) >= 32 or char in "\n\r\t" for char in text)
        for label in [
            "rankn-witness",
            "rankn-transform",
            "rankn-spectrum",
            "rankn-coefficients",
            "rankn-noncommutation",
            "rankn-power",
            "rankn-level-order",
        ]:
            assert text.count(r"\label{eq:" + label + "}") == 1
        words = " ".join(text.split())
        for phrase in [
            "forward transform only",
            "without a division by $N$",
            "unaveraged sum over momentum is twice this power",
            "does not keep only the momentum point $k=0$",
            "fixes this one structure-factor value",
            "All $N$ levels belong to the supplied parent",
            "does not claim that every coordinate participates",
            "If $G$ commutes with $A$",
        ]:
            assert phrase in words
        assert r"\tfrac14\|A-C\|_F^2>0" in text
        assert r"\frac{\delta^2}{2}>0" in text

    def test_source_inventory__binds_inputs_without_claiming_a_formal_update(
        self, repository_root: Path
    ) -> None:
        path = (
            repository_root
            / "calculations/Si/bulk/protocol"
            / "rank-n-proof-chapter-sources.json"
        )
        value: JsonValue = json.loads(path.read_bytes())
        assert type(value) is dict
        for key in [
            "numerical_replay",
            "formal_source_changes",
            "new_lean_build",
            "promotion_verified",
            "new_gate_acceptance",
        ]:
            assert value[key] is False
        sources = value["sources"]
        assert type(sources) is list and len(sources) == 3
        for row in sources:
            assert type(row) is dict
            relative = row["path"]
            assert type(relative) is str
            data = (repository_root / relative).read_bytes()
            assert len(data) == row["bytes"]
            assert hashlib.sha256(data).hexdigest() == row["sha256"]
        external = value["external_source_observation"]
        assert type(external) is dict
        assert external["inspection_only"] is True
        assert external["new_build"] is False
        assert external["promotion_verified"] is False
        rows = external["sources"]
        assert type(rows) is list and len(rows) == 5
        for row in rows:
            assert type(row) is dict
            digest = row["sha256"]
            assert type(digest) is str and re.fullmatch(r"[a-f0-9]{64}", digest)
        theorems = value["theorems"]
        assert type(theorems) is list
        assert [row["id"] for row in theorems if type(row) is dict] == [
            "BG-FOURIER-GAUGE-THM-013",
            "BG-FOURIER-GAUGE-THM-014",
        ]

    def test_crosswalk__resolves_reader_gap_without_closing_the_whole_audit(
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
        gaps = value["gaps"]
        assert type(gaps) is list
        found = {row["id"]: row for row in gaps if type(row) is dict}
        assert found["G04"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert found["G02"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert found["G03"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert found["G01"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert found["G09"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert found["G05"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert found["G06"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert found["G07"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert found["G08"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert found["G10"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert found["G11"]["finding_disposition"] == "MUST_FIX"
        history = value["coverage_followups"]
        assert type(history) is list and len(history) == 13
        row = history[0]
        assert type(row) is dict and row["formal_changes"] is False
        assert row["changed_units"] == ["S19", "S42"]
