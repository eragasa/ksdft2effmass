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
        "sql",
        [
            pytest.param(
                "UPDATE revisions SET payload='wrong native type' "
                "WHERE revision=X'7231';",
                id="wrong_native_type",
            ),
            pytest.param(
                "UPDATE revisions SET digest=X'00' WHERE revision=X'7231';",
                id="truncated_digest",
            ),
            pytest.param(
                "UPDATE revisions SET payload=X'01' WHERE revision=X'7231';",
                id="changed_bytes",
            ),
            pytest.param(
                "DELETE FROM revisions WHERE revision=X'7231';",
                id="missing_predecessor",
            ),
            pytest.param(
                "UPDATE heads SET revision=X'6d697373696e67';", id="dangling_head"
            ),
            pytest.param("DELETE FROM heads;", id="missing_head"),
            pytest.param(
                "UPDATE revisions SET stream='s'; UPDATE heads SET stream='s';",
                id="text_addresses_cannot_hide_from_blob_lookup",
            ),
            pytest.param(
                "UPDATE revisions SET predecessor=X'7232', "
                "digest=X'389e9e1d69eefe03591c0ef1b375e97ca"
                "eca3796e0be288faf800474b4559816' WHERE revision=X'7231';",
                id="cycle_with_valid_digest",
            ),
            pytest.param(
                "UPDATE store_format SET version='bad';", id="wrong_metadata_type"
            ),
            pytest.param(
                "ALTER TABLE heads ADD COLUMN unexpected BLOB;",
                id="malformed_recognized_schema",
            ),
        ],
    )
    def test__SQLiteAtomicRevisionStore__read_refuses_corrupt_closure(
        self, tmp_path: Path, sql: str
    ) -> None:
        """Evidence ID: SV-SQLITE-013

        Requirement: Malformed generic integrity is corrupt, never found or absence.

        Method: Apply one corruption to independent SQL fixture, then read and commit.

        Oracle: Native type, fixed digest, same-stream closure and acyclic
        history rules.

        Acceptance: Read corrupt without revision; commit error with integrity_failure;
        no revision inserted by attempted write.

        Interpretation: Failure detects malformed-row acceptance or destructive repair.

        Limitations: Cycle digest is independently framed to reach graph validation;
        coordinated rewriting of both data and hash is not authentication evidence.
        """
        path = tmp_path / "store.db"
        store = self.make_fixture(path)
        self.execute_sql(path, sql)
        before = self.observe_count(path)
        result = store.read(self.make_request())
        assert result.status is RevisionReadStatus.CORRUPT
        assert result.integrity_findings and result.revision is None
        written = store.commit(
            self.make_commit(revision="r3", predecessor="r2", key="k3")
        )
        assert written.status is CommitStatus.ERROR
        assert (
            written.failure is not None and written.failure.code == "integrity_failure"
        )
        assert self.observe_count(path) == before
