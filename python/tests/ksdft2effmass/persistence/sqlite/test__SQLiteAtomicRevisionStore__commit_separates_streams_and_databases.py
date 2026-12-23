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

    def test__SQLiteAtomicRevisionStore__commit_separates_streams_and_databases(
        self, tmp_path: Path
    ) -> None:
        """Evidence ID: SV-SQLITE-005

        Requirement: Revision labels are stream-local; keys are database-local.

        Method: Use the same revision label in two streams and the same key in a
        different physical database.

        Oracle: Explicit independent stream/database addresses and input bytes.

        Acceptance: All commits succeed and each addressed payload is unchanged.

        Interpretation: Failure detects global revision identity or hidden store state.

        Limitations: No cross-stream atomicity or co-location authorization follows.
        """
        first = self.make_store(tmp_path / "development.db")
        second = self.make_store(tmp_path / "scientific-synthetic.db")
        assert first.commit(self.make_commit()).status is CommitStatus.COMMITTED
        other = self.make_commit(stream="other", key="other-key", payload=b"other")
        assert first.commit(other).revision == other.candidate
        separate = self.make_commit(payload=b"separate")
        assert second.commit(separate).revision == separate.candidate
        assert first.read(self.make_request()).revision == self.make_commit().candidate
        assert first.read(self.make_request(stream="other")).revision == other.candidate
