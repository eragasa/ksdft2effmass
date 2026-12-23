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

    def test__SQLiteAtomicRevisionStore__commit_rejects_over_cap_without_partial_write(
        self, tmp_path: Path
    ) -> None:
        """Evidence ID: SV-SQLITE-017

        Requirement: Payload caps refuse oversize writes and reads, without truncation.

        Method: Write at cap then oversize, and reopen with a smaller cap.

        Oracle: Exact cap in bytes and independent row count.

        Acceptance: At-cap commits; over-cap write and read error with payload_limit,
        one complete row remains and no revision leaks on refusal.

        Interpretation: Failure detects partial payloads or mutation before
        resource refusal.

        Limitations: Native SQLite may impose smaller limits than configured.
        """
        path = tmp_path / "store.db"
        store = self.make_store(path, cap=2)
        assert store.commit(self.make_commit()).status is CommitStatus.COMMITTED
        result = store.commit(
            self.make_commit(revision="r2", predecessor="r1", key="k2", payload=b"big")
        )
        assert result.status is CommitStatus.ERROR
        assert result.failure is not None and result.failure.code == "payload_limit"
        read = self.make_store(path, cap=1).read(self.make_request())
        assert read.status is RevisionReadStatus.ERROR
        assert read.failure is not None and read.failure.code == "payload_limit"
        assert read.revision is None
        assert self.observe_count(path) == 1
