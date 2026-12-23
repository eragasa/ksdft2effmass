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

from ksdft2effmass.persistence import SQLiteAtomicRevisionStore

from .sqlite_revision_store_cases import SQLiteRevisionStoreFixture

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = SQLiteAtomicRevisionStore


class TestSQLiteAtomicRevisionStore(SQLiteRevisionStoreFixture):
    """Own local synthetic store evidence without retained instance state."""

    @pytest.mark.parametrize(
        "sql,observed",
        [
            pytest.param(
                "UPDATE revisions SET digest=X'00' WHERE revision=X'7231';",
                (("content_id", "content"), ("revision_id", "r1")),
                id="readable_historical_digest_failure",
            ),
            pytest.param(
                "UPDATE revisions SET content=X'6f62736572766564' "
                "WHERE revision=X'7231';",
                (("content_id", "observed"), ("revision_id", "r1")),
                id="changed_readable_content_is_not_request_identity",
            ),
            pytest.param(
                "UPDATE revisions SET payload='bad' WHERE revision=X'7231';",
                (("content_id", "content"), ("revision_id", "r1")),
                id="payload_native_type_failure",
            ),
            pytest.param(
                "UPDATE revisions SET schema_id=X'ff' WHERE revision=X'7231';",
                (("content_id", "content"), ("revision_id", "r1")),
                id="other_identity_unreadable",
            ),
            pytest.param(
                "UPDATE revisions SET content=X'ff' WHERE revision=X'7231';",
                (("revision_id", "r1"),),
                id="only_revision_readable",
            ),
            pytest.param(
                "UPDATE revisions SET revision=X'ff' WHERE revision=X'7231';",
                (("content_id", "content"),),
                id="only_content_readable",
            ),
            pytest.param(
                "UPDATE revisions SET revision='r1' WHERE revision=X'7231';",
                (("content_id", "content"),),
                id="native_address_failure_keeps_content",
            ),
            pytest.param(
                "UPDATE revisions SET content=X'ff', revision=X'ff' "
                "WHERE revision=X'7231';",
                (),
                id="neither_identity_readable",
            ),
            pytest.param(
                "DELETE FROM heads;",
                (("content_id", "content"), ("revision_id", "r1")),
                id="missing_head_keeps_surviving_revision",
            ),
            pytest.param(
                "UPDATE heads SET revision=X'6d697373696e67';",
                (("revision_id", "missing"),),
                id="dangling_head_keeps_only_stored_reference",
            ),
            pytest.param(
                "DELETE FROM revisions WHERE revision=X'7231';",
                (("content_id", "content"), ("revision_id", "r2")),
                id="missing_predecessor_keeps_referring_revision",
            ),
            pytest.param(
                "UPDATE revisions SET predecessor=X'7232', "
                "digest=X'389e9e1d69eefe03591c0ef1b375e97ca"
                "eca3796e0be288faf800474b4559816' WHERE revision=X'7231';",
                (("content_id", "content"), ("revision_id", "r2")),
                id="cycle_keeps_revisited_revision",
            ),
            pytest.param(
                "UPDATE heads SET revision=X'7231';",
                (("content_id", "content"), ("revision_id", "r2")),
                id="orphan_keeps_unreachable_revision",
            ),
            pytest.param(
                "UPDATE store_format SET version='bad';",
                (),
                id="metadata_failure_does_not_fabricate_revision",
            ),
        ],
    )
    def test__SQLiteAtomicRevisionStore__read_retains_readable_corrupt_identities(
        self,
        tmp_path: Path,
        sql: str,
        observed: tuple[tuple[str, str | None], ...],
    ) -> None:
        """Evidence ID: SV-SQLITE-029

        Requirement: Corrupt outcomes retain sorted readable stored revision/content
        identities without returning a revision or claiming reconciliation success.

        Method: Mutate one native SQL fixture field or closure edge and read both
        latest and an explicit successor whose history includes the affected row.

        Oracle: Literal stored labels or head reference; invalid native types and
        invalid UTF-8 are not readable identity observations.

        Acceptance: Exact fault-local observation tuple, corrupt status and integrity
        finding; no payload, mismatch fields, expected identities or validity claim.

        Interpretation: Failure detects discarded readable evidence or substitution
        of requested identities for actual stored observations.

        Limitations: Labels are observations only, not verified content identities;
        one fault is reported, not an aggregate database-integrity audit.
        """
        path = tmp_path / "store.db"
        store = self.make_fixture(path)
        self.execute_sql(path, sql)
        self.assert_corrupt_identities(store.read(self.make_request()), observed)
        self.assert_corrupt_identities(store.read(self.make_request("r2")), observed)
