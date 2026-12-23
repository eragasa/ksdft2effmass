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

from ksdft2effmass.persistence import RevisionReadStatus, SQLiteAtomicRevisionStore

from .sqlite_revision_store_cases import SQLiteRevisionStoreFixture

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = SQLiteAtomicRevisionStore


class TestSQLiteAtomicRevisionStore(SQLiteRevisionStoreFixture):
    """Own local synthetic store evidence without retained instance state."""

    def test__SQLiteAtomicRevisionStore__read_reopens_exact_history(
        self, tmp_path: Path
    ) -> None:
        """Evidence ID: SV-SQLITE-001

        Requirement: Complete initial and successor revisions survive reopen with
        explicit historical versus latest addressing and established absence.

        Method: Commit hand-specified revisions and read through a fresh instance.

        Oracle: Exact supplied public revision fields and explicit address contract.

        Acceptance: Every field and byte equals its input; latest is the successor;
        explicit and latest missing observations are absent without a revision.

        Interpretation: Failure detects incomplete storage or implicit selection.

        Limitations: Local synthetic process, not hardware durability evidence.
        """
        path = tmp_path / "store.db"
        first = self.make_commit()
        second = self.make_commit(
            revision="r2", predecessor="r1", key="k2", payload=b"next"
        )
        store = self.make_store(path)
        assert store.commit(first).revision == first.candidate
        assert store.commit(second).revision == second.candidate
        reopened = self.make_store(path)
        historical = reopened.read(self.make_request("r1"))
        assert historical.status is RevisionReadStatus.FOUND
        assert historical.revision == first.candidate
        assert historical.expectations_matched is None
        assert historical.requested_revision_id is None
        assert reopened.read(self.make_request()).revision == second.candidate
        absent = reopened.read(self.make_request("missing"))
        assert absent.status is RevisionReadStatus.ABSENT
        assert absent.requested_revision_id == "missing"
        assert absent.revision is None
        assert absent.absence_observation
        assert (
            reopened.read(self.make_request(stream="missing")).status
            is RevisionReadStatus.ABSENT
        )
