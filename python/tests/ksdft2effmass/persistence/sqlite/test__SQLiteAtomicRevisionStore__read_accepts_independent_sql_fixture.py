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

from ksdft2effmass.persistence import Revision, SQLiteAtomicRevisionStore

from .sqlite_revision_store_cases import SQLiteRevisionStoreFixture

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = SQLiteAtomicRevisionStore


class TestSQLiteAtomicRevisionStore(SQLiteRevisionStoreFixture):
    """Own local synthetic store evidence without retained instance state."""

    def test__SQLiteAtomicRevisionStore__read_accepts_independent_sql_fixture(
        self, tmp_path: Path
    ) -> None:
        """Evidence ID: SV-SQLITE-012

        Requirement: Supported private format and integrity framing preserve
        independent bytes.

        Method: Load hand-authored SQL and observe both historical and latest revisions.

        Oracle: Fixture literals and hand-specified public records, not
        serializer output.

        Acceptance: r1 and r2 are found with all six exact fields and bytes.

        Interpretation: Failure detects correlated serializer round-trip defects.

        Limitations: This private v1 format is not a domain wire or migration promise.
        """
        store = self.make_fixture(tmp_path / "store.db")
        assert store.read(self.make_request("r1")).revision == Revision(
            "s", "r1", None, "schema", "content", b"\x00\xff"
        )
        assert store.read(self.make_request()).revision == Revision(
            "s", "r2", "r1", "schema", "content", b"\x02"
        )
