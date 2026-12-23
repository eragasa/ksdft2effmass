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

from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from threading import Barrier

import pytest

from ksdft2effmass.persistence import CommitStatus, SQLiteAtomicRevisionStore

from .sqlite_revision_store_cases import SQLiteRevisionStoreFixture

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = SQLiteAtomicRevisionStore


class TestSQLiteAtomicRevisionStore(SQLiteRevisionStoreFixture):
    """Own local synthetic store evidence without retained instance state."""

    @pytest.mark.parametrize(
        "initialized",
        [
            pytest.param(False, id="concurrent_bootstrap"),
            pytest.param(True, id="existing_predecessor"),
        ],
    )
    def test__SQLiteAtomicRevisionStore__commit_serializes_competing_writers(
        self, tmp_path: Path, initialized: bool
    ) -> None:
        """Evidence ID: SV-SQLITE-006

        Requirement: Competing connections from one expected slot commit at most one.

        Method: Coordinate two worker threads, each owning a separate store connection.

        Oracle: Exactly one winner and one CAS conflict, independently counted rows.

        Acceptance: One committed, one conflict; head equals winning candidate and
        row count is one new revision plus the optional original.

        Interpretation: Failure detects initialization races or non-atomic CAS.

        Limitations: Bounded local contention, not throughput or fairness evidence.
        """
        path = tmp_path / "store.db"
        predecessor = "r1" if initialized else None
        if initialized:
            assert (
                self.make_store(path).commit(self.make_commit()).status
                is CommitStatus.COMMITTED
            )
        barrier = Barrier(2)
        left = self.make_commit(revision="left", predecessor=predecessor, key="left")
        right = self.make_commit(revision="right", predecessor=predecessor, key="right")
        with ThreadPoolExecutor(max_workers=2) as pool:
            a = pool.submit(self.commit_at_barrier, path, barrier, left)
            b = pool.submit(self.commit_at_barrier, path, barrier, right)
            results = (a.result(timeout=10), b.result(timeout=10))
        assert sorted(result.status for result in results) == [
            CommitStatus.COMMITTED,
            CommitStatus.CONFLICT,
        ]
        winner = next(
            result for result in results if result.status is CommitStatus.COMMITTED
        )
        loser = next(
            result for result in results if result.status is CommitStatus.CONFLICT
        )
        assert loser.conflict_code == "compare_and_swap"
        assert (
            self.make_store(path).read(self.make_request()).revision == winner.revision
        )
        assert self.observe_count(path) == (2 if initialized else 1)
