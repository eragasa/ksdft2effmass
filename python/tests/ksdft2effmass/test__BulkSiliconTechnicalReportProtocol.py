"""Trace technical-report enrichment to unchanged source material."""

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


class TestBulkSiliconTechnicalReportProtocol:
    """Documented topics and authenticated bytes do not establish validation."""

    def test_new_chapters__keep_the_six_section_shape_and_claim_limits(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        master = (protocol / "protocol.tex").read_text()
        for name in [
            "gauge-alignment-and-locality",
            "literal-and-refitted-shell-reduction",
        ]:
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
            assert "402-point" in chapter
            assert "producer-checked" in chapter
        shell = (
            protocol / "chapters/literal-and-refitted-shell-reduction.tex"
        ).read_text()
        shell_words = " ".join(shell.split())
        assert "not an infeasibility certificate" in shell_words
        assert "only 444 retained records with optimizer success" in shell_words
        assert "not prospective scientific acceptance limits" in shell_words
        gauge = (protocol / "chapters/gauge-alignment-and-locality.tex").read_text()
        assert "native shell inventory" in gauge
        assert "does not reconstruct" in gauge
        assert "oracle control" in gauge

    def test_source_inventory__preserves_all_eleven_figures_and_nine_records(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        value: JsonValue = json.loads(
            (protocol / "technical-report-chapter-sources.json").read_bytes()
        )
        assert type(value) is dict
        rows = value["sources"]
        assert type(rows) is list and len(rows) == 20
        figures: dict[str, set[str]] = {
            "gauge-alignment-and-locality": set(),
            "literal-and-refitted-shell-reduction": set(),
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
                name, tex_path = row["chapter"], row["tex_path"]
                assert type(name) is str and type(tex_path) is str
                assert (protocol / tex_path).resolve() == repository_root / path
                figures[name].add(tex_path)
            else:
                assert row["role"] == "existing-report-request-or-result"
                records += 1
        assert records == 9
        assert len(figures["gauge-alignment-and-locality"]) == 9
        assert len(figures["literal-and-refitted-shell-reduction"]) == 2
        for name, expected in figures.items():
            chapter = (protocol / "chapters" / f"{name}.tex").read_text()
            actual = re.findall(r"\\includegraphics\[[^\]]*\]\{([^}]+)\}", chapter)
            assert len(actual) == len(expected) and set(actual) == expected

    def test_coverage_record__accounts_for_every_v2_subsection_without_closing_v1(
        self, repository_root: Path
    ) -> None:
        bulk = repository_root / "calculations/Si/bulk"
        source = (bulk / "technical-report/v2/technical-report-v2.tex").read_text()
        coverage = (bulk / "protocol/technical-report-coverage.md").read_text()
        for heading in re.findall(r"^\\subsection\{(.*)\}", source, re.MULTILINE):
            assert "| " + heading + " |" in coverage
        assert "not yet complete as reader-oriented mini-papers" in coverage
        assert "Vogl" in coverage and "rank failures" in coverage
        assert (
            "wider ICMSEP paper/presentation coverage request also remains open"
            in coverage
        )
