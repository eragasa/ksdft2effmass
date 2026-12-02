"""Keep completed band-edge chapters tied to existing results and figures."""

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


class TestBulkSiliconBandEdgeProtocol:
    """Documentation checks do not rerun or independently validate the analyses."""

    def test_completed_studies__are_separate_six_section_chapters(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        master = (protocol / "protocol.tex").read_text()
        names = ["conduction-band-fidelity", "valence-band-fidelity"]
        for name in names:
            assert master.count(r"\input{chapters/" + name + "}") == 1
            chapter = (protocol / "chapters" / f"{name}.tex").read_text()
            assert re.findall(r"\\section\{([^}]+)\}", chapter) == [
                "Abstract",
                "Introduction",
                "Theory",
                "Methodology",
                "Data and Results",
                "Discussion",
            ]
            assert "producer-checked" in chapter
            assert "source-relative" in chapter
            assert "402-point" in chapter
        assert (
            master.index("chapters/conduction-band-fidelity")
            < master.index("chapters/valence-band-fidelity")
            < master.index("chapters/conduction-band-gauge-sensitivity")
        )
        assert master.index("chapters/valence-band-fidelity") < master.index(
            "chapters/valence-gauge-sensitivity"
        )

    def test_all_nine_figures_and_six_records__keep_their_exact_bytes(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        value: JsonValue = json.loads(
            (protocol / "band-edge-chapter-sources.json").read_bytes()
        )
        assert type(value) is dict
        assert value["numerical_analysis_rerun"] is False
        assert value["figures_regenerated"] is False
        assert value["validation_402_values_opened"] is False
        rows = value["sources"]
        assert type(rows) is list and len(rows) == 15
        figures: dict[str, set[str]] = {
            "conduction-band-fidelity": set(),
            "valence-band-fidelity": set(),
        }
        records = 0
        for row in rows:
            assert type(row) is dict
            path = row["path"]
            assert type(path) is str
            payload = (repository_root / path).read_bytes()
            assert len(payload) == row["bytes"]
            assert hashlib.sha256(payload).hexdigest() == row["sha256"]
            if row["role"] == "existing-figure":
                chapter, tex_path = row["chapter"], row["tex_path"]
                assert type(chapter) is str and type(tex_path) is str
                assert (protocol / tex_path).resolve() == repository_root / path
                figures[chapter].add(tex_path)
            else:
                assert row["role"] == "existing-request-or-result"
                records += 1
        assert records == 6
        assert len(figures["conduction-band-fidelity"]) == 3
        assert len(figures["valence-band-fidelity"]) == 6
        for name, expected in figures.items():
            chapter = (protocol / "chapters" / f"{name}.tex").read_text()
            actual = re.findall(r"\\includegraphics\[[^\]]*\]\{([^}]+)\}", chapter)
            assert len(actual) == len(expected) and set(actual) == expected

    def test_named_analyses__are_documented_not_replaced_by_gauge_proposals(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        conduction = (protocol / "chapters/conduction-band-fidelity.tex").read_text()
        valence = (protocol / "chapters/valence-band-fidelity.tex").read_text()
        for heading in [
            "Valley locations and gap changes",
            "Hessians, principal masses and stencil sensitivity",
            "DOS and conductivity summaries",
            "From fitted losses to independent interpolation",
        ]:
            assert r"\subsection{" + heading + "}" in conduction
        for heading in [
            "Cluster splitting and subspace rotation",
            "Directional dispersions and unstable scalar fits",
            "Multiband curvature and coefficient fidelity",
            "High-symmetry gaps and dense bandwidths",
        ]:
            assert r"\subsection{" + heading + "}" in valence
        assert "$53.2\\%$" in conduction
        assert "$0.02495$~meV" in valence
        assert "not HH, LH or split-off masses" in valence
        assert "no numerical reconstruction" in valence
