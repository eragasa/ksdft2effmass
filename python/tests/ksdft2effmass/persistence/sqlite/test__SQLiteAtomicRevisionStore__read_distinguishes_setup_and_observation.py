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

from ksdft2effmass.persistence import RevisionReadStatus, SQLiteAtomicRevisionStore

from .sqlite_revision_store_cases import SQLiteRevisionStoreFixture

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = SQLiteAtomicRevisionStore


class TestSQLiteAtomicRevisionStore(SQLiteRevisionStoreFixture):
    """Own local synthetic store evidence without retained instance state."""

    def test__SQLiteAtomicRevisionStore__read_distinguishes_setup_and_observation(
        self, tmp_path: Path
    ) -> None:
        """Evidence ID: SV-SQLITE-018

        Requirement: Setup error differs from uncertainty after observation begins.

        Method: Use missing parent then inject SQLite interruption during observation.

        Oracle: Explicit phase boundaries, sanitized failure codes and no
        presence claim.

        Acceptance: Missing parent is open_failed error without directory creation;
        interrupted read is read_interrupted indeterminate without payload.

        Interpretation: Failure detects false absence or leaked native diagnostics.

        Limitations: Private seam injects failure only, not a success oracle.
        """
        path = tmp_path / "missing" / "store.db"
        result = self.make_store(path).read(self.make_request())
        assert result.status is RevisionReadStatus.ERROR
        assert result.failure is not None and result.failure.code == "open_failed"
        assert result.failure.operation_phase == "read.open"
        assert not path.parent.exists()
        store = self.make_store(tmp_path / "store.db")
        with patch.object(
            SQLiteAtomicRevisionStore,
            "_stream",
            staticmethod(self.interrupt_observation),
        ):
            interrupted = store.read(self.make_request())
        assert interrupted.status is RevisionReadStatus.INDETERMINATE
        assert (
            interrupted.failure is not None
            and interrupted.failure.code == "read_interrupted"
        )
        assert interrupted.revision is None and "sensitive" not in str(interrupted)
