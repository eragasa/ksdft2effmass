r"""Software verification of ``ResearchMonographCitationSnapshotCompiler``.

Evidence profile: routine

Bounded artifact scope: exact repository-owned monograph graph, bibliography,
rendered citation semantics, immutable locators, and target-owned identities.

Facet and represented meaning

The compiler represents one complete citation snapshot without TeX execution or
manuscript excerpts.

Intrinsic and cross-object scope

Evidence covers the accepted repository baseline, deterministic reconstruction,
origin accounting, locator closure, and the supported public import route.

VVUQ and scientific exclusions

This is structural software verification. It establishes no bibliographic metadata
truth, source support for claims, rights or use admission, scientific validation, UQ,
or human acceptance.
"""

from collections import Counter
from pathlib import Path

import pytest

from ksdft2effmass.campaigns.research_monograph.citation_snapshot import (
    ManuscriptCitationOrigin,
    ManuscriptCitationPriority,
    ManuscriptCitationSnapshot,
    ResearchMonographCitationSnapshotCompiler,
    ResearchMonographCitationSnapshotRequest,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = ResearchMonographCitationSnapshotCompiler


class TestResearchMonographCitationSnapshotCompiler:
    """Own frozen regression and separate working-composition citation evidence."""

    @pytest.fixture(autouse=True)
    def bind_baseline(self, citation_baseline_repository: Path) -> None:
        """Use the pinned historical inputs without depending on the dirty tree."""
        self.baseline_repository = citation_baseline_repository

    def test_method__execute__matches_authorized_repository_baseline(self) -> None:
        """Evidence ID: SV-CITATION-SNAPSHOT-COMPILER-001

        Requirement: The compiler must cover the authorized monograph graph and
        rendered citation semantics while recording the exact frozen baseline
        repository revision.

        Acceptance: The result has 49 files, 138 groups, 257 calls, 329 occurrences,
        43 todos, 138 bibliography entries, two source gaps, and no closure gaps.
        """
        snapshot = self.compile_repository()

        assert (
            snapshot.repository_revision
            == (Path(__file__).parent / "resources/baseline-revision.txt")
            .read_text(encoding="ascii")
            .strip()
        )
        assert len(snapshot.repository_revision) == 40
        assert set(snapshot.repository_revision) <= set("0123456789abcdef")
        assert len(snapshot.source_files) == 49
        assert len(snapshot.include_instances) == 49
        assert len(snapshot.groups) == 138
        assert len(snapshot.calls) == 257
        assert len(snapshot.occurrences) == 329
        assert len(snapshot.todos) == 43
        assert len(snapshot.bibliography_entries) == 138
        assert len(snapshot.source_gaps) == 2
        assert snapshot.source_files[-1].source_path == (
            "docs/publications/research-monograph/appendices/"
            "M-preliminary-silicon-work.tex"
        )
        assert snapshot.missing_keys == ()
        assert snapshot.duplicate_keys == ()
        assert snapshot.uncited_keys == ()

    def test_method__execute__preserves_origin_priority_and_gap_partitions(
        self,
    ) -> None:
        """Evidence ID: SV-CITATION-SNAPSHOT-COMPILER-002

        Requirement: Direct, editorial-generated, priority, and non-key
        unresolved-source records must remain separately countable without conflating
        source gaps with
        missing bibliography keys.

        Acceptance: Exact origin/priority partitions and 14 generated-only groups are
        retained; both source gaps have no invented citation group.
        """
        snapshot = self.compile_repository()

        assert Counter(value.origin for value in snapshot.occurrences) == {
            ManuscriptCitationOrigin.DIRECT: 251,
            ManuscriptCitationOrigin.CITATION_TODO_EXPANSION: 78,
        }
        assert Counter(value.priority for value in snapshot.todos) == {
            ManuscriptCitationPriority.HIGH: 10,
            ManuscriptCitationPriority.MEDIUM: 27,
            ManuscriptCitationPriority.LOW: 6,
        }
        assert (
            sum(group.direct_occurrence_count == 0 for group in snapshot.groups) == 14
        )
        assert (
            sum(
                bool(group.direct_occurrence_count and group.generated_occurrence_count)
                for group in snapshot.groups
            )
            == 30
        )
        assert tuple(
            value.placeholder_identifier for value in snapshot.source_gaps
        ) == ("XXXXXX", "XXXX")

    def test_method__execute__is_deterministic_and_uses_no_references_ids(self) -> None:
        """Evidence ID: SV-CITATION-SNAPSHOT-COMPILER-003

        Requirement: Equal exact repository inputs must produce equal immutable
        snapshots and leave References-owned observation identities unset.

        Acceptance: Two independent compilations compare equal and all 138 target
        bibliography entries have a null source observation binding.
        """
        first = self.compile_repository()
        second = self.compile_repository()

        assert first == second
        assert first.snapshot_id.startswith("citation-snapshot:")
        assert all(
            entry.source_bibliography_observation_id is None
            for entry in first.bibliography_entries
        )

    def test_method__execute__retains_excerpt_free_immutable_locators(self) -> None:
        """Evidence ID: SV-CITATION-SNAPSHOT-COMPILER-004

        Requirement: API-facing locators must use path, content identity, include
        order, byte span, line, and column without manuscript excerpts.

        Acceptance: Every occurrence locator is bounded by its source byte count and
        exposes exactly the documented locator fields.
        """
        snapshot = self.compile_repository()

        assert set(snapshot.occurrences[0].locator.__dataclass_fields__) == {
            "source_path",
            "source_content_identity",
            "include_index",
            "byte_start",
            "byte_end",
            "line",
            "column",
        }
        assert all(
            occurrence.locator.byte_start
            < occurrence.locator.byte_end
            <= occurrence.locator.source_content_identity.byte_count
            for occurrence in snapshot.occurrences
        )
        assert all(
            not value.locator.source_path.startswith("/")
            for value in snapshot.occurrences
        )

    def test_method__execute__covers_expanded_working_composition(
        self, expanded_monograph_repository: Path
    ) -> None:
        """Evidence ID: SV-CITATION-SNAPSHOT-COMPILER-005.

        Requirement: The expanded working composition is tested independently of
        the unchanged historical 49-file regression expectations.

        Acceptance: Chapter 9 is consumed and Appendix N is retired into existing
        domain chapters/supporting Appendix B; the composition has 50 TeX files,
        259 calls, 331 occurrences, and the same 138 bibliography entries,
        with no missing, duplicate, or uncited keys. The magnetic extension
        cites the QE input manual directly in the bulk-parent chapter.

        Limitations: The local fixture HEAD authenticates copied working bytes,
        not a committed research revision, claim support, or publication status.
        """
        snapshot = (
            SUT()
            .execute(
                ResearchMonographCitationSnapshotRequest(
                    expanded_monograph_repository.as_posix()
                )
            )
            .snapshot
        )
        assert len(snapshot.source_files) == 50
        assert len(snapshot.include_instances) == 50
        assert len(snapshot.calls) == 259
        assert len(snapshot.occurrences) == 331
        assert len(snapshot.bibliography_entries) == 138
        # The existing cutoff citation note is not the new spin-input citation.
        assert tuple(
            occurrence.locator.source_path
            for occurrence in snapshot.occurrences
            if occurrence.key == "quantumEspressoPwInput"
            and occurrence.origin is ManuscriptCitationOrigin.DIRECT
        ) == (
            "docs/publications/research-monograph/chapters/first-principles-bulk-parent.tex",
        )
        paths = {source.source_path for source in snapshot.source_files}
        prefix = "docs/publications/research-monograph/"
        assert (
            prefix + "chapters/symmetry-actions-and-represented-subspaces.tex" in paths
        )
        assert (
            prefix + "appendices/N-auxiliary-mathematical-constructions.tex"
            not in paths
        )
        for relocated_source in (
            "chapters/admissible-sets-and-certificates.tex",
            "chapters/bloch-periodic-finite-differences.tex",
            "chapters/composite-band-gauge-alignment.tex",
            "chapters/periodic-geometry.tex",
            "chapters/bulk-representations.tex",
            "appendices/B-hilbert-schmidt-and-frobenius.tex",
        ):
            assert prefix + relocated_source in paths
        assert snapshot.missing_keys == ()
        assert snapshot.duplicate_keys == ()
        assert snapshot.uncited_keys == ()

    def compile_repository(self) -> ManuscriptCitationSnapshot:
        """Compile the authenticated frozen baseline through the supported API."""
        repository_root = self.baseline_repository
        return (
            SUT()
            .execute(
                ResearchMonographCitationSnapshotRequest(repository_root.as_posix())
            )
            .snapshot
        )
