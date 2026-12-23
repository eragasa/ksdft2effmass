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

from ksdft2effmass.persistence import (
    CommitStatus,
    RevisionReadRequest,
    RevisionReadStatus,
    RevisionSelector,
    SQLiteAtomicRevisionStore,
)

from .sqlite_revision_store_cases import SQLiteRevisionStoreFixture

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = SQLiteAtomicRevisionStore


class TestSQLiteAtomicRevisionStore(SQLiteRevisionStoreFixture):
    """Own local synthetic store evidence without retained instance state."""

    def test__SQLiteAtomicRevisionStore__commit_reconciles_lost_acknowledgement(
        self, tmp_path: Path
    ) -> None:
        """Evidence ID: SV-SQLITE-010

        Requirement: Exception after a real COMMIT remains indeterminate
        until reconciled.

        Method: Inject lost acknowledgement, reopen and bind all expectation slots.

        Oracle: Public exact reconciliation and independent SQL count after replay.

        Acceptance: Indeterminate with sanitized commit_unacknowledged failure;
        fresh found confirms exact candidate and replay leaves one row.

        Interpretation: Failure detects guessed rollback or success from missing ack.

        Limitations: Narrow private seam controls failure only; SQLite commits for real.
        """
        path = tmp_path / "store.db"
        store = self.make_store(path)
        with patch.object(
            SQLiteAtomicRevisionStore,
            "_commit_transaction",
            staticmethod(self.lose_acknowledgement),
        ):
            result = store.commit(self.make_commit())
        assert result.status is CommitStatus.INDETERMINATE
        assert (
            result.failure is not None
            and result.failure.code == "commit_unacknowledged"
        )
        assert result.failure.operation_phase == "commit.acknowledge"
        assert result.revision is None
        assert "sensitive" not in str(result)
        request = RevisionReadRequest(
            "reconcile",
            "s",
            RevisionSelector.EXPLICIT_REVISION,
            "r1",
            None,
            "schema",
            "content",
            "k1",
        )
        found = self.make_store(path).read(request)
        assert found.status is RevisionReadStatus.FOUND
        assert found.expectations_matched is True
        assert found.revision == self.make_commit().candidate
        assert store.commit(self.make_commit()).status is CommitStatus.COMMITTED
        assert self.observe_count(path) == 1
