"""Check the scientific opening as documentation, not new scientific validation."""

import hashlib
import json
import re
from pathlib import Path

import pytest

from silicon_protocol_source_support import silicon_reader_source_bytes

type JsonValue = (
    None | bool | int | float | str | list[JsonValue] | dict[str, JsonValue]
)

pytestmark = [pytest.mark.software_verification]


class TestBulkSiliconScientificOpeningProtocol:
    def test_chapter__opens_with_scientific_questions_not_a_directory_tree(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        text = (
            protocol / "chapters/study-location-and-computational-environment.tex"
        ).read_text()
        assert r"\chapter{Scientific Aim and Computational Setting}" in text
        assert r"\label{ch:study-location}" in text
        assert re.findall(r"\\section\{([^}]+)\}", text) == [
            "Abstract",
            "Introduction",
            "Theory",
            "Methodology",
            "Data and Results",
            "Discussion",
        ]
        assert r"\begin{verbatim}" not in text
        for phrase in [
            "physical model, a retained operator and a matrix are distinct",
            "physical inner product",
            "aligned spaces",
            "parent-adequacy targets",
            "not its DFT parent",
            "not final physical hole or acceptor parameters",
            "unobserved 402-point confirmation inventory",
            "The last remains unopened",
            "No numerical result was generated for this chapter",
        ]:
            assert phrase in text

    def test_environment__retains_dated_observations_outside_main_narrative(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        notes = (protocol / "computational-environment-notes.md").read_text()
        prior = protocol / (
            "editorial-history/first-chapter-before-scientific-rewrite.tex.txt"
        )
        assert len(prior.read_bytes()) == 12604
        assert hashlib.sha256(prior.read_bytes()).hexdigest() == (
            "c5950dc7e224aaf8a321955ece18cb487e8eb8c19d23c2c28075de27be675cf2"
        )
        for phrase in [
            "25 November 2026",
            "not a new inspection",
            "not a current relocation plan",
            "3.14.6",
            "2.5.1",
            "1.18.0",
            "0.1.3.dev0",
            "0.1.0.dev0",
            "~/qe/",
            "~/projectkoios/ksdft2effmass/Si/bulk/",
            "parent-source/",
            "wannier-source/",
        ]:
            assert phrase in notes
        master = (protocol / "protocol.tex").read_text()
        assert "editorial-history" not in master
        assert len(re.findall(r"\\input\{chapters/[^}]+\}", master)) == 24

    def test_sources__bind_actual_retained_sources_without_changing_settings(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        value: JsonValue = json.loads(
            (protocol / "first-chapter-scientific-setting-sources.json").read_bytes()
        )
        assert type(value) is dict
        sources = value["sources"]
        assert type(sources) is list and len(sources) == 12
        for row in sources:
            assert type(row) is dict
            path = row["path"]
            assert type(path) is str
            data = silicon_reader_source_bytes(repository_root, path)
            assert row["bytes"] == len(data)
            assert row["sha256"] == hashlib.sha256(data).hexdigest()
        for flag in [
            "fresh_environment_inspection",
            "numerical_replay",
            "source_settings_changed",
            "confirmation_values_accessed",
            "formal_changes",
            "scientific_acceptance",
            "bibliography_authentication",
        ]:
            assert value[flag] is False

    def test_coverage__closes_only_the_opening_narrative_requirement(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        value: JsonValue = json.loads(
            (protocol / "icmsep-coverage-crosswalk.json").read_bytes()
        )
        assert type(value) is dict
        units, gaps, history = (
            value["units"],
            value["gaps"],
            value["coverage_followups"],
        )
        assert type(units) is list and type(gaps) is list and type(history) is list
        rows = {row["id"]: row for row in units if type(row) is dict}
        findings = {row["id"]: row for row in gaps if type(row) is dict}
        assert rows["P03"]["status"] == "COVERED"
        assert findings["G12"]["finding_disposition"] == "NO_ACTION_REQUIRED"
        assert findings["G11"]["finding_disposition"] == "MUST_FIX"
        assert value["review_outcome"] == "CHANGES_REQUIRED"
        assert value["scientific_acceptance"] is False
        assert len(history) == 13
        assert type(history[12]) is dict
        assert history[12]["resolved_documentation_gap"] == "G12"
        assert history[12]["fresh_environment_inspection"] is False
