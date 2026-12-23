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
    RevisionReadRequest,
    RevisionReadStatus,
    RevisionSelector,
    SQLiteAtomicRevisionStore,
)

from .sqlite_revision_store_cases import SQLiteRevisionStoreFixture

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = SQLiteAtomicRevisionStore


class TestSQLiteAtomicRevisionStore(SQLiteRevisionStoreFixture):
    """Own local synthetic store evidence without retained instance state."""

    @pytest.mark.parametrize(
        "field",
        [
            pytest.param("content_id", id="content"),
            pytest.param("schema_id", id="schema"),
            pytest.param("predecessor_revision_id", id="predecessor"),
            pytest.param("idempotency_id", id="idempotency"),
            pytest.param("all", id="all_expectations"),
        ],
    )
    def test__SQLiteAtomicRevisionStore__read_reports_only_conflicting_expectations(
        self, tmp_path: Path, field: str
    ) -> None:
        """Evidence ID: SV-SQLITE-011

        Requirement: Mismatch reports the full expected set and only conflicting
        observed identities.

        Method: Read independent fixture r1 with one or all expectations changed.

        Oracle: Hand-authored fixture fields and sorted public expectation vocabulary.

        Acceptance: Mismatch contains exactly sorted conflicting observations
        and no payload.

        Interpretation: Failure detects incomplete reconciliation or result leakage.

        Limitations: No domain payload schema is interpreted.
        """
        store = self.make_fixture(tmp_path / "store.db")
        expected = (
            (
                "content_id",
                "different" if field in ("all", "content_id") else "content",
            ),
            (
                "idempotency_id",
                "different" if field in ("all", "idempotency_id") else "k1",
            ),
            (
                "predecessor_revision_id",
                "different" if field in ("all", "predecessor_revision_id") else None,
            ),
            ("schema_id", "different" if field in ("all", "schema_id") else "schema"),
        )
        request = RevisionReadRequest(
            "reconcile",
            "s",
            RevisionSelector.EXPLICIT_REVISION,
            "r1",
            expected[2][1],
            expected[3][1],
            expected[0][1],
            expected[1][1],
        )
        result = store.read(request)
        actual = (
            ("content_id", "content"),
            ("idempotency_id", "k1"),
            ("predecessor_revision_id", None),
            ("schema_id", "schema"),
        )
        assert result.status is RevisionReadStatus.MISMATCH
        assert result.expected_identities == expected
        assert result.observed_identities == (
            actual
            if field == "all"
            else tuple(pair for pair in actual if pair[0] == field)
        )
        assert result.mismatched_fields == (
            tuple(name for name, _ in actual) if field == "all" else (field,)
        )
        assert result.requested_revision_id == "r1"
        assert result.revision is None
