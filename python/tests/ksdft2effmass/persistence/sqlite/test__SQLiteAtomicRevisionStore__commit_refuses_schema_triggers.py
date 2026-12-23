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
        "body",
        [
            pytest.param(
                "UPDATE revisions SET payload=X'01' WHERE revision=X'7232';",
                id="candidate_bytes_changed",
            ),
            pytest.param(
                "UPDATE revisions SET payload=X'01' WHERE revision=X'7231';",
                id="historical_bytes_changed",
            ),
            pytest.param(
                "DELETE FROM heads WHERE stream=X'6f74686572'; "
                "DELETE FROM revisions WHERE stream=X'6f74686572';",
                id="different_stream_deleted",
            ),
            pytest.param(
                "UPDATE revisions SET payload=X'01' WHERE stream=X'6f74686572';",
                id="different_stream_payload_changed",
            ),
            pytest.param(
                "UPDATE store_format SET version=2;",
                id="store_metadata_changed",
            ),
        ],
    )
    def test__SQLiteAtomicRevisionStore__commit_refuses_schema_triggers(
        self, tmp_path: Path, body: str
    ) -> None:
        """Evidence ID: SV-SQLITE-028

        Requirement: Unowned triggers must not permit a single-stream append to
        alter candidate bytes, existing history, another stream or store metadata.

        Method: Install an AFTER INSERT trigger with one destructive SQL body, then
        read, replay and submit a successor without removing the trigger.

        Oracle: Byte-identical database after refusal; exact original revisions and
        supported metadata remain readable after explicit test-only trigger removal.

        Acceptance: Read corrupt; replay and successor integrity_failure errors;
        unchanged file, two original rows and absent successor after trigger removal.

        Interpretation: Failure exposes admitted executable schema or destructive
        repair; early refusal is not evidence of rollback after insertion.

        Limitations: Generic integrity detection is not authentication against an
        actor rewriting the entire file after the transaction.
        """
        path = tmp_path / "store.db"
        store = self.make_store(path)
        assert store.commit(self.make_commit()).status is CommitStatus.COMMITTED
        other = self.make_commit(stream="other", key="other-key", payload=b"other")
        assert store.commit(other).status is CommitStatus.COMMITTED
        self.execute_sql(
            path,
            "CREATE TRIGGER alter_revision AFTER INSERT ON revisions BEGIN "
            f"{body} END;",
        )
        before = path.read_bytes()
        assert store.read(self.make_request()).status is RevisionReadStatus.CORRUPT
        replay = store.commit(self.make_commit())
        assert replay.status is CommitStatus.ERROR
        assert replay.failure is not None and replay.failure.code == "integrity_failure"
        result = store.commit(
            self.make_commit(revision="r2", predecessor="r1", key="k2")
        )
        assert result.status is CommitStatus.ERROR
        assert result.failure is not None and result.failure.code == "integrity_failure"
        assert path.read_bytes() == before
        assert self.observe_count(path) == 2
        self.execute_sql(path, "DROP TRIGGER alter_revision;")
        reopened = self.make_store(path)
        assert (
            reopened.read(self.make_request()).revision == self.make_commit().candidate
        )
        assert (
            reopened.read(self.make_request(stream="other")).revision == other.candidate
        )
        assert (
            reopened.read(self.make_request("r2")).status is RevisionReadStatus.ABSENT
        )
