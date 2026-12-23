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

import sqlite3
from pathlib import Path

import pytest

from ksdft2effmass.persistence import (
    CommitStatus,
    RevisionReadStatus,
    SQLiteAtomicRevisionStore,
)

from .sqlite_revision_store_cases import SQLiteRevisionStoreFixture

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = SQLiteAtomicRevisionStore


class TestSQLiteAtomicRevisionStore(SQLiteRevisionStoreFixture):
    """Own local synthetic store evidence without retained instance state."""

    def test__SQLiteAtomicRevisionStore__commit_reports_busy_without_retry(
        self, tmp_path: Path
    ) -> None:
        """Evidence ID: SV-SQLITE-007

        Requirement: Lock contention is operational error, never CAS conflict.

        Method: Hold a raw IMMEDIATE transaction and use zero timeout, then release.

        Oracle: Native lock ownership and exact candidate retry after release.

        Acceptance: Error with busy code and no presence claim; retry commits once.

        Interpretation: Failure detects hidden retries or guessed conflicts.

        Limitations: No timing lower bound or starvation guarantee is asserted.
        """
        path = tmp_path / "store.db"
        store = self.make_store(path, timeout=0)
        assert store.read(self.make_request()).status is RevisionReadStatus.ABSENT
        with sqlite3.connect(path) as lock:
            lock.execute("BEGIN IMMEDIATE")
            result = store.commit(self.make_commit())
            assert result.status is CommitStatus.ERROR
            assert result.failure is not None and result.failure.code == "busy"
            assert result.revision is None and result.observed_revision_id is None
        assert store.commit(self.make_commit()).status is CommitStatus.COMMITTED
        assert self.observe_count(path) == 1
