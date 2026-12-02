"""Check the editorial inventory, not the correctness of its scientific sources."""

from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from pathlib import Path

import pytest

type JsonValue = (
    None | bool | int | float | str | list[JsonValue] | dict[str, JsonValue]
)

pytestmark = [pytest.mark.software_verification]


class TestBulkSiliconIcmsepCoverageProtocol:
    """Keep complete source enumeration separate from scientific coverage."""

    def test_units__enumerates_every_paper_heading_and_source_frame(
        self, repository_root: Path
    ) -> None:
        bulk = repository_root / "calculations/Si/bulk/protocol"
        value: JsonValue = json.loads(
            (bulk / "icmsep-coverage-crosswalk.json").read_bytes()
        )
        assert type(value) is dict
        units = value["units"]
        assert type(units) is list and len(units) == 113
        publication = repository_root / "docs/publications/papers/Ragasa2026icmsep/v1"
        paper = (publication / "manuscript.tex").read_text()
        deck = (publication / "presentation/presentation.tex").read_text()
        headings = re.findall(
            r"^\\(?:section|subsection)\*?\{(.*)\}$", paper, re.MULTILINE
        )
        frames = list(
            re.finditer(r"\\begin\{frame\}(?:\[[^\]]*\])?(?:\{([^\n]*)\})?", deck)
        )
        mapped_headings: list[str] = []
        mapped_frames: list[int] = []
        identifiers: list[str] = []
        for row in units:
            assert type(row) is dict
            identifier, title = row["id"], row["title"]
            assert type(identifier) is str and type(title) is str
            identifiers.append(identifier)
            if row["kind"] in {"section", "section*", "subsection"}:
                mapped_headings.append(title)
            elif row["kind"] == "frame":
                start = row["start_line"]
                assert type(start) is int
                mapped_frames.append(start)
        assert len(identifiers) == len(set(identifiers))
        assert mapped_headings == headings and len(headings) == 67
        assert mapped_frames == [deck[: m.start()].count("\n") + 1 for m in frames]
        assert len(mapped_frames) == 43
        assert {"P-ABSTRACT", "P-TITLE", "P-REFS"}.issubset(identifiers)

    def test_bindings__authenticates_sources_assets_and_included_figure_claims(
        self, repository_root: Path
    ) -> None:
        bulk = repository_root / "calculations/Si/bulk/protocol"
        value: JsonValue = json.loads(
            (bulk / "icmsep-coverage-crosswalk.json").read_bytes()
        )
        assert type(value) is dict
        sources, assets = value["source_bindings"], value["assets"]
        assert type(sources) is list and len(sources) == 35
        assert type(assets) is list and len(assets) == 47
        identities: list[dict[str, JsonValue]] = []
        for source in sources:
            assert type(source) is dict
            identities.append(source)
        for asset in assets:
            assert type(asset) is dict
            identity = asset["identity"]
            assert type(identity) is dict
            identities.append(identity)
            relative, line = asset["source"], asset["source_line"]
            written, homes = asset["written_path"], asset["chapter_targets"]
            assert type(relative) is str and type(line) is int
            assert type(written) is str and type(homes) is list
            source_lines = (repository_root / relative).read_text().splitlines()
            nearby = "\n".join(source_lines[line - 1 : line + 2])
            assert written in nearby
            if asset["status"] == "EXACT_INCLUDED":
                assert homes
                for home in homes:
                    assert type(home) is str
                    chapter = (repository_root / home).read_text()
                    figures = re.findall(
                        r"\\includegraphics(?:\[[\s\S]*?\])?\s*\{([^}]+)\}",
                        chapter,
                    )
                    hashes = {
                        hashlib.sha256((bulk / f).read_bytes()).hexdigest()
                        for f in figures
                    }
                    assert identity["sha256"] in hashes
        for identity in identities:
            relative = identity["path"]
            assert type(relative) is str
            assert not Path(relative).is_absolute()
            data = (repository_root / relative).read_bytes()
            assert len(data) == identity["bytes"]
            assert hashlib.sha256(data).hexdigest() == identity["sha256"]
        assert Counter(a["status"] for a in assets if type(a) is dict) == {
            "EXACT_INCLUDED": 37,
            "MISSING": 1,
            "ALTERNATE_VERSION": 2,
            "STRUCTURAL": 7,
        }

    def test_assessments__keeps_missing_theory_and_authority_limits_explicit(
        self, repository_root: Path
    ) -> None:
        bulk = repository_root / "calculations/Si/bulk/protocol"
        value: JsonValue = json.loads(
            (bulk / "icmsep-coverage-crosswalk.json").read_bytes()
        )
        assert type(value) is dict
        assert value["review_outcome"] == "CHANGES_REQUIRED"
        assert value["operator_request"] == "NONE"
        for key in [
            "numerical_replay",
            "reference_verification",
            "scientific_acceptance",
        ]:
            assert value[key] is False
        citations = value["citation_key_inventory"]
        assert type(citations) is dict
        reader, paper = citations["reader"], citations["paper"]
        assert type(reader) is dict and type(paper) is dict
        reader_keys, paper_keys = reader["inline_keys"], paper["inline_keys"]
        assert type(reader_keys) is list and type(paper_keys) is list
        assert len(reader_keys) == 6 and len(paper_keys) == 30
        assert "Vogl1983" in reader_keys and "vogl1983" in paper_keys
        units, gaps = value["units"], value["gaps"]
        assert type(units) is list and type(gaps) is list
        gap_ids = {gap["id"] for gap in gaps if type(gap) is dict}
        for row in units:
            assert type(row) is dict
            assert row["status"] in {"COVERED", "PARTIAL", "MISSING", "STRUCTURAL"}
            remaining, homes = row["gaps"], row["chapter_targets"]
            assert type(remaining) is list and type(homes) is list
            assert set(remaining).issubset(gap_ids)
            if row["status"] in {"PARTIAL", "MISSING"}:
                assert remaining
            if row["status"] == "COVERED":
                assert homes
            if row["id"] in {"P04", "S03", "S04"}:
                assert row["status"] == "COVERED" and "G01" in remaining
            if row["id"] in {"S07", "S08", "S09", "S10", "S11", "S29"}:
                assert row["status"] == "COVERED" and "G09" in remaining
            if row["id"] == "S32":
                assert row["status"] == "COVERED" and "G10" in remaining
            if row["id"] == "P15":
                assert row["status"] == "COVERED" and "G03" in remaining
                assert homes == [
                    "calculations/Si/bulk/protocol/chapters/"
                    "dispersive-rank-two-benchmark.tex"
                ]
            if row["id"] in {"P10", "P48", "S16"}:
                assert row["status"] == "COVERED" and "G02" in remaining
                assert homes == [
                    "calculations/Si/bulk/protocol/chapters/"
                    "rank-two-compatibility-geometry.tex"
                ]
            if row["id"] in {"S19", "S42"}:
                assert row["status"] == "COVERED" and "G04" in remaining
                assert homes == [
                    "calculations/Si/bulk/protocol/chapters/"
                    "finite-rank-gauge-locality-separation.tex"
                ]
            for home in homes:
                assert type(home) is str
                assert (repository_root / home).is_file()
        text = (bulk / "icmsep-coverage-crosswalk.md").read_text()
        for phrase in [
            "402-point values stay unopened",
            "not a numerical or physical validation",
        ]:
            assert phrase in text

    def test_navigation__keeps_audit_outside_chapter_composition(
        self, repository_root: Path
    ) -> None:
        bulk = repository_root / "calculations/Si/bulk"
        for path in [
            bulk / "protocol/README.md",
            bulk / "protocol/technical-report-coverage.md",
            bulk / "research-protocol/README.md",
        ]:
            assert "icmsep-coverage-crosswalk.md" in path.read_text()
        master = (bulk / "protocol/protocol.tex").read_text()
        assert len(re.findall(r"\\input\{chapters/[^}]+\}", master)) == 24
        assert "icmsep-coverage-crosswalk" not in master
        text = (bulk / "protocol/icmsep-coverage-crosswalk.md").read_text()
        for target in re.findall(r"\]\(([^)]+)\)", text):
            assert (bulk / "protocol" / target).is_file()
