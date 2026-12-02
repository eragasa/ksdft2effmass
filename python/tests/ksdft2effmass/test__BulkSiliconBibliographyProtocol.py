"""Software checks for retained bibliography integration, not reference validation."""

import hashlib
import json
import re
from pathlib import Path

import pytest

type JsonValue = (
    None | bool | int | float | str | list[JsonValue] | dict[str, JsonValue]
)

pytestmark = [pytest.mark.software_verification]


class TestBulkSiliconBibliographyProtocol:
    def test_resources__retain_exact_entry_bytes_and_keys(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        value: JsonValue = json.loads(
            (protocol / "bibliography-integration-sources.json").read_bytes()
        )
        assert type(value) is dict
        resources = value["resources"]
        assert type(resources) is list and len(resources) == 4
        counts = []
        for resource in resources:
            assert type(resource) is dict
            path = resource["path"]
            assert type(path) is str
            data = (repository_root / path).read_bytes()
            assert resource["sha256"] == hashlib.sha256(data).hexdigest()
            assert resource["bytes"] == len(data)
            text = data.decode()
            matches = list(re.finditer(r"(?m)^@(\w+)\{([^,]+),", text))
            entries = resource["entries"]
            assert type(entries) is list
            assert resource["entry_count"] == len(matches) == len(entries)
            counts.append(len(entries))
            for index, entry in enumerate(entries):
                assert type(entry) is dict
                match = matches[index]
                end = (
                    matches[index + 1].start()
                    if index + 1 < len(matches)
                    else len(text)
                )
                raw = text[match.start() : end].rstrip().encode()
                assert entry["key"] == match[2]
                assert entry["entry_sha256"] == hashlib.sha256(raw).hexdigest()
        assert counts == [6, 5, 31, 138]

    def test_consumers__preserve_exact_case_and_source_locations(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        value: JsonValue = json.loads(
            (protocol / "bibliography-integration-sources.json").read_bytes()
        )
        assert type(value) is dict
        consumers = value["consumers"]
        assert type(consumers) is list and len(consumers) == 26
        keys: dict[str, set[str]] = {}
        for consumer in consumers:
            assert type(consumer) is dict
            path, scope = consumer["path"], consumer["scope"]
            assert type(path) is str and type(scope) is str
            data = (repository_root / path).read_bytes()
            assert consumer["sha256"] == hashlib.sha256(data).hexdigest()
            text = data.decode()
            expected: list[dict[str, str | int]] = []
            for match in re.finditer(
                r"\\((?:no)?cite\w*)\*?(?:\[[^\]]*\])*\{([^}]+)\}", text
            ):
                for key in match[2].split(","):
                    expected.append(
                        dict(
                            command=match[1],
                            key=key.strip(),
                            line=text[: match.start()].count("\n") + 1,
                        )
                    )
                    keys.setdefault(scope, set()).add(key.strip())
            assert consumer["occurrences"] == expected
        assert {scope: len(rows) for scope, rows in keys.items()} == {
            "paper": 30,
            "presentation": 63,
            "reader": 11,
        }
        catalog = (protocol / "bibliography/source-reference-catalogs.tex").read_text()
        selected = re.search(r"\\nocite\{([^*}]+)\}", catalog)
        assert selected is not None
        assert set(selected[1].split(",")) == keys["presentation"]
        assert "Vogl1983" in keys["reader"]
        assert "vogl1983" in keys["paper"]
        assert "LuttingerKohn1955" in keys["paper"]
        assert "luttingerKohn1955" in keys["presentation"]

    def test_backend__isolates_resources_without_renaming_keys(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        master = (protocol / "protocol.tex").read_text()
        catalog = (protocol / "bibliography/source-reference-catalogs.tex").read_text()
        assert r"backend=biber,style=numeric,sorting=none" in master
        assert r"\bibliographystyle" not in master
        assert r"\bibliography{" not in master
        assert master.index(r"\begin{refsection}") < master.index(r"\input{chapters/")
        assert master.index(r"\end{refsection}") < master.index(
            r"\input{bibliography/source-reference-catalogs}"
        )
        assert catalog.count(r"\begin{refsection}[") == 2
        assert catalog.count(r"\end{refsection}") == 2
        for resource in [
            "docs/publications/papers/Ragasa2026icmsep/v1/references.bib",
            "docs/publications/research-monograph/references.bib",
        ]:
            assert rf"\begin{{refsection}}[../../../../{resource}]" in catalog
        assert r"\nocite{*}" in catalog
        assert "Plenum Press" in catalog and "Springer" in catalog
        assert "no external bibliographic verification" in catalog
        assert "Authentic reference and contextual review remains incomplete" in catalog
        config = (protocol / ".latexmkrc").read_text()
        assert "openout_any" not in config

    def test_coverage__does_not_promote_authentic_review_or_scientific_acceptance(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        value: JsonValue = json.loads(
            (protocol / "bibliography-integration-sources.json").read_bytes()
        )
        assert type(value) is dict
        for flag in [
            "external_verification",
            "fresh_claim_to_source_review",
            "formal_changes",
            "numerical_replay",
            "scientific_acceptance",
            "original_sources_edited",
        ]:
            assert value[flag] is False
        overlaps = value["shared_doi_observations"]
        assert type(overlaps) is list and len(overlaps) == 27
        for overlap in overlaps:
            assert type(overlap) is dict
            assert overlap["adjudicated"] is False
        crosswalk: JsonValue = json.loads(
            (protocol / "icmsep-coverage-crosswalk.json").read_bytes()
        )
        assert type(crosswalk) is dict
        assert crosswalk["review_outcome"] == "CHANGES_REQUIRED"
        assert crosswalk["scientific_acceptance"] is False
        gaps = crosswalk["gaps"]
        assert type(gaps) is list
        assert type(gaps[10]) is dict
        assert gaps[10]["id"] == "G11"
        assert gaps[10]["finding_disposition"] == "MUST_FIX"
        history = crosswalk["coverage_followups"]
        assert type(history) is list and len(history) == 13
        assert type(history[11]) is dict
        assert history[11]["partially_addressed_documentation_gap"] == "G11"
        assert history[11]["authentic_citation_review_complete"] is False
