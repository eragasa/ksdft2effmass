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

from dataclasses import FrozenInstanceError
from pathlib import Path

import pytest

from ksdft2effmass.persistence import SQLiteAtomicRevisionStore

from .sqlite_revision_store_cases import SQLiteRevisionStoreFixture

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = SQLiteAtomicRevisionStore


class TestSQLiteAtomicRevisionStore(SQLiteRevisionStoreFixture):
    """Own local synthetic store evidence without retained instance state."""

    def test__SQLiteAtomicRevisionStore__results_retain_immutable_correlations(
        self, tmp_path: Path
    ) -> None:
        """Evidence ID: SV-SQLITE-025

        Requirement: Store-produced observations retain exact source and
        distinct result identities.

        Method: Commit and read twice, checking correlation and attempted mutation.

        Oracle: Input identities, fixed implementation/version and immutable
        result contract.

        Acceptance: Exact correlations, independent result IDs, no mutable result
        or revision.

        Interpretation: Failure detects observation/source identity substitution.

        Limitations: Random observation IDs are not persistence or provenance
        authentication.
        """
        store = self.make_store(tmp_path / "store.db")
        commit = self.make_commit()
        result = store.commit(commit)
        request = self.make_request("r1")
        first, second = store.read(request), store.read(request)
        assert (result.idempotency_id, result.stream_id) == ("k1", "s")
        assert (first.request_id, first.stream_id, first.selector) == (
            request.request_id,
            request.stream_id,
            request.selector,
        )
        assert (
            first.store_implementation_id
            == "ksdft2effmass.persistence.SQLiteAtomicRevisionStore"
        )
        assert first.store_version_id == "1"
        assert (
            first.result_id != second.result_id and first.result_id != result.result_id
        )
        with pytest.raises(FrozenInstanceError):
            first.result_id = "changed"  # type: ignore[misc]
        assert first.revision is not None
        with pytest.raises(FrozenInstanceError):
            first.revision.payload = b"changed"  # type: ignore[misc]
