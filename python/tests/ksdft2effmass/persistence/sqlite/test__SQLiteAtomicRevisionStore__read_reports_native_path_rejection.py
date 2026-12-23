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

    def test__SQLiteAtomicRevisionStore__read_reports_native_path_rejection(
        self, tmp_path: Path
    ) -> None:
        """Evidence ID: SV-SQLITE-027

        Requirement: A native opener rejecting an absolute Path is an open error.

        Method: Construct an effect-free store with a NUL-containing filename and
        invoke both public operations.

        Oracle: Native filesystem names prohibit NUL, without a new Path grammar
        imposed by the public constructor.

        Acceptance: Both operations return error with open_failed and no revision.

        Interpretation: Failure leaks a driver exception instead of a closed result.

        Limitations: No file is created and no calculation path is accessed.
        """
        store = self.make_store(tmp_path / "invalid\x00database")
        read = store.read(self.make_request())
        written = store.commit(self.make_commit())
        assert read.status is RevisionReadStatus.ERROR
        assert written.status is CommitStatus.ERROR
        assert read.failure is not None and read.failure.code == "open_failed"
        assert written.failure is not None and written.failure.code == "open_failed"
        assert read.revision is None and written.revision is None
