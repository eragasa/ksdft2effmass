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

    @pytest.mark.parametrize(
        "kind,status",
        [
            pytest.param(
                "unrelated", RevisionReadStatus.INCOMPATIBLE, id="unrelated_database"
            ),
            pytest.param("native", RevisionReadStatus.CORRUPT, id="not_a_database"),
        ],
    )
    def test__SQLiteAtomicRevisionStore__read_preserves_existing_nonstore_content(
        self, tmp_path: Path, kind: str, status: RevisionReadStatus
    ) -> None:
        """Evidence ID: SV-SQLITE-015

        Requirement: Existing unrelated or non-database files must not be initialized.

        Method: Supply an unrelated SQL table or non-database bytes.

        Oracle: Original exact file bytes and closed compatibility/integrity outcomes.

        Acceptance: Expected refusal without revision or file mutation.

        Interpretation: Failure detects destructive bootstrap or fabricated absence.

        Limitations: These are synthetic files, never retained calculation data.
        """
        path = tmp_path / "store.db"
        if kind == "unrelated":
            self.execute_sql(
                path,
                "CREATE TABLE other (value TEXT); "
                "INSERT INTO other VALUES ('retained');",
            )
        else:
            path.write_bytes(b"not a sqlite database\x00" * 20)
        before = path.read_bytes()
        result = self.make_store(path).read(self.make_request())
        assert result.status is status
        assert result.revision is None
        assert path.read_bytes() == before
