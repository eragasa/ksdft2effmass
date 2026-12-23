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

    def test__SQLiteAtomicRevisionStore__commit_replays_original_after_head_advances(
        self, tmp_path: Path
    ) -> None:
        """Evidence ID: SV-SQLITE-002

        Requirement: Exact idempotency replay precedes CAS and returns the original.

        Method: Advance a stream then resubmit its first commit via a new instance.

        Oracle: Original candidate and independently queried SQL revision count.

        Acceptance: Replay is committed with original revision, two rows remain,
        and latest still identifies the successor.

        Interpretation: Failure detects stale-CAS replay or duplicated history.

        Limitations: Cross-process persistence is separately exercised by crash tests.
        """
        path = tmp_path / "store.db"
        store = self.make_store(path)
        first = self.make_commit()
        assert store.commit(first).status is CommitStatus.COMMITTED
        assert (
            store.commit(
                self.make_commit(revision="r2", predecessor="r1", key="k2")
            ).status
            is CommitStatus.COMMITTED
        )
        replay = self.make_store(path).commit(first)
        assert replay.status is CommitStatus.COMMITTED
        assert replay.revision == first.candidate
        assert self.observe_count(path) == 2
        latest = store.read(self.make_request()).revision
        assert latest is not None and latest.revision_id == "r2"
