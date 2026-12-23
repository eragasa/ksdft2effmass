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
from unittest.mock import patch

import pytest

from ksdft2effmass.persistence import CommitStatus, SQLiteAtomicRevisionStore

from .sqlite_revision_store_cases import SQLiteRevisionStoreFixture

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = SQLiteAtomicRevisionStore


class TestSQLiteAtomicRevisionStore(SQLiteRevisionStoreFixture):
    """Own local synthetic store evidence without retained instance state."""

    def test__SQLiteAtomicRevisionStore__commit_keeps_confirmation_on_close_trouble(
        self, tmp_path: Path
    ) -> None:
        """Evidence ID: SV-SQLITE-019

        Requirement: Close trouble cannot erase an acknowledged commit observation.

        Method: Inject a close diagnostic after closing the real connection.

        Oracle: Fresh reopened candidate and independently committed result status.

        Acceptance: Committed result includes diagnostic and exact candidate persists.

        Interpretation: Failure detects invented rollback after established commit.

        Limitations: Narrow fault injection does not reproduce a native close failure.
        """
        path = tmp_path / "store.db"
        with patch.object(
            SQLiteAtomicRevisionStore, "_close", staticmethod(self.close_with_failure)
        ):
            result = self.make_store(path).commit(self.make_commit())
        assert result.status is CommitStatus.COMMITTED
        assert result.diagnostics == (
            "connection_close_failed; established observation retained",
        )
        assert (
            self.make_store(path).read(self.make_request()).revision
            == self.make_commit().candidate
        )
