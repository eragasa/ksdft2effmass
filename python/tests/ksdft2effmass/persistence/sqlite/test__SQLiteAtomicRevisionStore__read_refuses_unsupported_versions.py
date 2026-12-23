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

    @pytest.mark.parametrize(
        "sql,version",
        [
            pytest.param(
                "UPDATE store_format SET version=2;", "store.2", id="unsupported_store"
            ),
            pytest.param(
                "UPDATE revisions SET envelope=2 WHERE revision=X'7231';",
                "envelope.2",
                id="unsupported_envelope",
            ),
        ],
    )
    def test__SQLiteAtomicRevisionStore__read_refuses_unsupported_versions(
        self, tmp_path: Path, sql: str, version: str
    ) -> None:
        """Evidence ID: SV-SQLITE-014

        Requirement: Unknown store or envelope version is incompatible and
        never migrated.

        Method: Modify one fixture version and attempt read and write.

        Oracle: Explicit private v1 support boundary and unchanged database bytes.

        Acceptance: Incompatible with exact version, commit unsupported_version error,
        database bytes unchanged and no revision returned.

        Interpretation: Failure detects guessed compatibility or implicit migration.

        Limitations: Caller schema_id is intentionally not treated as envelope version.
        """
        path = tmp_path / "store.db"
        store = self.make_fixture(path)
        self.execute_sql(path, sql)
        before = path.read_bytes()
        result = store.read(self.make_request())
        assert result.status is RevisionReadStatus.INCOMPATIBLE
        assert result.unsupported_version_ids == (version,)
        assert result.revision is None
        written = store.commit(
            self.make_commit(revision="r3", predecessor="r2", key="k3")
        )
        assert written.status is CommitStatus.ERROR
        assert (
            written.failure is not None
            and written.failure.code == "unsupported_version"
        )
        assert path.read_bytes() == before
