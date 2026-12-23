r"""Software verification of ``SQLiteAtomicRevisionStore``.

Evidence profile: claim_bearing

Bounded artifact scope: SQLiteAtomicRevisionStore local revision storage.

Facet and represented meaning

Exact opaque revisions, replay, consistency, private integrity and closed failures
are checked against the accepted persistence architecture and independent SQL data.

Intrinsic and cross-object scope

The store owns transaction policy; predecessor DataObject constructor evidence is
not duplicated. Fixture processes execute only installed Python against scratch.

VVUQ and scientific exclusions

Software verification only: no scientific calculation, domain validity, hardware
power-loss, network-filesystem, performance or human-acceptance claim.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from ksdft2effmass.persistence import CommitStatus, SQLiteAtomicRevisionStore

from .sqlite_revision_store_cases import SQLiteRevisionStoreFixture

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = SQLiteAtomicRevisionStore


class TestSQLiteAtomicRevisionStore(SQLiteRevisionStoreFixture):
    """Own local synthetic store evidence without retained instance state."""

    def test__SQLiteAtomicRevisionStore__commit_distinguishes_revision_and_cas(
        self, tmp_path: Path
    ) -> None:
        """Evidence ID: SV-SQLITE-004

        Requirement: Address collision and stale expected head are distinct conflicts.

        Method: Use a fresh key for an existing address then a new stale candidate.

        Oracle: Existing r1 head and accepted conflict ordering.

        Acceptance: Revision collision then compare_and_swap, expected None and
        observed r1, with no additional row.

        Interpretation: Failure detects conflict collapse or mutation on refusal.

        Limitations: Synthetic single-stream cases only.
        """
        path = tmp_path / "store.db"
        store = self.make_store(path)
        assert store.commit(self.make_commit()).status is CommitStatus.COMMITTED
        assert (
            store.commit(self.make_commit(key="other")).conflict_code
            == "revision_collision"
        )
        result = store.commit(self.make_commit(revision="r2", key="k2"))
        assert result.status is CommitStatus.CONFLICT
        assert result.conflict_code == "compare_and_swap"
        assert result.expected_revision_id is None
        assert result.observed_revision_id == "r1"
        assert self.observe_count(path) == 1
