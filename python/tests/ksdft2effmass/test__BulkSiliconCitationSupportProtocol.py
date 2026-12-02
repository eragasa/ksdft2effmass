"""Check bounded citation-review scope, not primary-source truth or validation."""

import hashlib
import json
import re
from pathlib import Path

import pytest

type JsonValue = (
    None | bool | int | float | str | list[JsonValue] | dict[str, JsonValue]
)

pytestmark = [pytest.mark.software_verification]


class TestBulkSiliconCitationSupportProtocol:
    def test_inventory__accounts_for_every_chapter_and_exact_inline_key(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        value: JsonValue = json.loads(
            (protocol / "citation-support-review.json").read_bytes()
        )
        assert type(value) is dict
        chapters = value["chapters"]
        assert type(chapters) is list and len(chapters) == 24
        actual_paths = {
            str(p.relative_to(repository_root))
            for p in (protocol / "chapters").glob("*.tex")
        }
        seen: set[str] = set()
        keys: set[str] = set()
        groups = 0
        cited_chapters = 0
        for chapter in chapters:
            assert type(chapter) is dict
            path = chapter["path"]
            assert type(path) is str
            seen.add(path)
            data = (repository_root / path).read_bytes()
            assert chapter["sha256"] == hashlib.sha256(data).hexdigest()
            assert chapter["bytes"] == len(data)
            text = data.decode()
            matches = list(re.finditer(r"\\cite\w*\{([^}]+)\}", text))
            occurrences: list[dict[str, str | int]] = []
            for match in matches:
                for key in match[1].split(","):
                    keys.add(key.strip())
                    occurrences.append(
                        dict(
                            command="cite",
                            key=key.strip(),
                            line=text[: match.start()].count("\n") + 1,
                        )
                    )
            assert chapter["inline_occurrences"] == occurrences
            assert chapter["citation_contexts_checked"] == bool(matches)
            assert chapter["uncited_external_claims_reviewed"] is False
            groups += len(matches)
            cited_chapters += bool(matches)
        assert seen == actual_paths
        assert len(keys) == 11 and groups == 6 and cited_chapters == 3
        checks = value["reference_checks"]
        assert type(checks) is list and len(checks) == 11
        assert {r["key"] for r in checks if type(r) is dict} == keys

    def test_support__does_not_promote_retained_records_to_primary_reading(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        value: JsonValue = json.loads(
            (protocol / "citation-support-review.json").read_bytes()
        )
        assert type(value) is dict
        checks = value["reference_checks"]
        assert type(checks) is list
        support: dict[str, str] = {}
        for row in checks:
            assert type(row) is dict
            key, status = row["key"], row["support"]
            assert type(key) is str and type(status) is str
            assert row["primary_text_read_in_this_review"] is False
            assert row["fresh_source_authentication"] is False
            support[key] = status
        assert {k for k, s in support.items() if s == "retained-record-only"} == {
            "Vogl1983",
            "AiiDAWannier90Workflows310",
            "MahdisadjadiGist",
            "Phillpot2026",
        }
        assert sum(s == "primary-text-review-needed" for s in support.values()) == 7
        for flag in [
            "external_lookup",
            "fresh_primary_source_reads",
            "primary_source_claim_review_complete",
            "all_external_claims_reviewed",
            "numerical_replay",
            "formal_changes",
            "confirmation_values_accessed",
            "scientific_acceptance",
            "bibliography_metadata_changed",
        ]:
            assert value[flag] is False
        assert value["global_review_outcome"] == "CHANGES_REQUIRED"

    def test_wording__separates_background_capability_and_provenance_roles(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        vogl = (protocol / "chapters/vogl-empirical-control-and-lcao.tex").read_text()
        compare = (
            protocol / "chapters/untested-reduction-families-and-source-hypotheses.tex"
        ).read_text()
        optimizer = (
            protocol / "chapters/optimizer-trajectories-and-decision-history.tex"
        ).read_text()
        assert "not been checked here against the displayed tetrahedral" in vogl
        assert "not a checked attribution" in compare
        assert "does not establish a constrained-fitting" in compare
        assert "do not\nestablish the proposed joint causal mechanism" in compare
        assert "earlier moderate-protocol inspection is not evidence" in optimizer
        assert "No new upstream source inspection" in optimizer
        catalog = (protocol / "bibliography/source-reference-catalogs.tex").read_text()
        assert "does not\ncertify their support for every associated claim" in catalog
        report = (protocol / "citation-support-review.md").read_text()
        assert "remaining 21 chapters have no inline literature citations" in report
        assert "not** a finding that their claims are unsupported" in report
        assert "Seven require **primary-text review**" in report

    def test_sources__bind_records_and_keep_the_full_review_open(
        self, repository_root: Path
    ) -> None:
        protocol = repository_root / "calculations/Si/bulk/protocol"
        value: JsonValue = json.loads(
            (protocol / "citation-support-review.json").read_bytes()
        )
        assert type(value) is dict
        sources = value["sources"]
        assert type(sources) is list and len(sources) == 9
        for source in sources:
            assert type(source) is dict
            path = source["path"]
            assert type(path) is str
            data = (repository_root / path).read_bytes()
            assert source["bytes"] == len(data)
            assert source["sha256"] == hashlib.sha256(data).hexdigest()
        crosswalk: JsonValue = json.loads(
            (protocol / "icmsep-coverage-crosswalk.json").read_bytes()
        )
        assert type(crosswalk) is dict
        assert crosswalk["reference_verification"] is False
        assert crosswalk["review_outcome"] == "CHANGES_REQUIRED"
        followup = crosswalk["citation_support_review_followup"]
        assert type(followup) is dict
        assert followup["complete_authentic_citation_review"] is False
        assert followup["retained_record_only"] == 4
        assert followup["primary_text_review_needed"] == 7
