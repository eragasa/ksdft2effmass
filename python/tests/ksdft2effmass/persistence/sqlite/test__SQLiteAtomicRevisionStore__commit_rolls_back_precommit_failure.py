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
from functools import partial
from pathlib import Path
from unittest.mock import patch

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

    def test__SQLiteAtomicRevisionStore__commit_rolls_back_precommit_failure(
        self, tmp_path: Path
    ) -> None:
        """Evidence ID: SV-SQLITE-008

        Requirement: A head-write failure must roll back the already inserted revision.

        Method: Deny the native head INSERT through sqlite3's authorizer after
        recording the real transaction's revision count, then submit a successor.

        Oracle: Fresh public reads and independent SQL row count after failure.

        Acceptance: Two rows are visible before head-write denial; error then
        leaves one original row, original head, and candidate absent on reopen.

        Interpretation: Failure detects split insertion/head transactions.

        Limitations: Native authorizer denial is software injection, not hardware loss.
        """
        path = tmp_path / "store.db"
        store = self.make_store(path)
        assert store.commit(self.make_commit()).status is CommitStatus.COMMITTED
        connection = sqlite3.connect(path, isolation_level=None)
        observed_counts: list[int] = []
        connection.set_authorizer(
            partial(self.refuse_head_insert, connection, observed_counts)
        )
        with patch.object(
            SQLiteAtomicRevisionStore, "_connect", return_value=connection
        ):
            result = store.commit(
                self.make_commit(revision="r2", predecessor="r1", key="k2")
            )
        assert observed_counts == [2]
        assert result.status is CommitStatus.ERROR
        assert result.failure is not None and result.failure.code == "sqlite_failure"
        assert self.observe_count(path) == 1
        assert (
            self.make_store(path).read(self.make_request()).revision
            == self.make_commit().candidate
        )
        assert store.read(self.make_request("r2")).status is RevisionReadStatus.ABSENT
