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
    Commit,
    CommitStatus,
    Revision,
    SQLiteAtomicRevisionStore,
)

from .sqlite_revision_store_cases import SQLiteRevisionStoreFixture

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = SQLiteAtomicRevisionStore


class TestSQLiteAtomicRevisionStore(SQLiteRevisionStoreFixture):
    """Own local synthetic store evidence without retained instance state."""

    @pytest.mark.parametrize(
        "changed",
        [
            pytest.param(
                Revision("other", "r1", None, "schema", "content", b"\x00\xff"),
                id="stream",
            ),
            pytest.param(
                Revision("s", "other", None, "schema", "content", b"\x00\xff"),
                id="revision",
            ),
            pytest.param(
                Revision("s", "r1", "other", "schema", "content", b"\x00\xff"),
                id="predecessor_expectation",
            ),
            pytest.param(
                Revision("s", "r1", None, "other", "content", b"\x00\xff"), id="schema"
            ),
            pytest.param(
                Revision("s", "r1", None, "schema", "other", b"\x00\xff"), id="content"
            ),
            pytest.param(
                Revision("s", "r1", None, "schema", "content", b"changed"),
                id="bytes_same_content_label",
            ),
        ],
    )
    def test__SQLiteAtomicRevisionStore__commit_rejects_changed_idempotency(
        self, tmp_path: Path, changed: Revision
    ) -> None:
        """Evidence ID: SV-SQLITE-003

        Requirement: Reusing one key with any changed bound field conflicts.

        Method: Commit an original then vary one field under the same key.

        Oracle: Complete Commit equality, independent of caller content label.

        Acceptance: Idempotency collision, no revision in result, one stored row.

        Interpretation: Failure detects digest-only or partially bound replay.

        Limitations: Database-wide keys do not coordinate separate databases.
        """
        path = tmp_path / "store.db"
        store = self.make_store(path)
        assert store.commit(self.make_commit()).status is CommitStatus.COMMITTED
        result = store.commit(Commit(changed.predecessor_revision_id, changed, "k1"))
        assert result.status is CommitStatus.CONFLICT
        assert result.conflict_code == "idempotency_collision"
        assert result.revision is None
        assert self.observe_count(path) == 1
