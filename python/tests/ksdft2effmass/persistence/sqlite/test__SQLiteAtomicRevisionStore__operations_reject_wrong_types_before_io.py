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

    def test__SQLiteAtomicRevisionStore__operations_reject_wrong_types_before_io(
        self, tmp_path: Path
    ) -> None:
        """Evidence ID: SV-SQLITE-024

        Requirement: read and commit require their exact immutable public records.

        Method: Supply closed wrong-type values at the call sites.

        Oracle: Public argument exception contract and absent file.

        Acceptance: TypeError for both calls before database I/O.

        Interpretation: Failure detects erased software input or partial execution.

        Limitations: Record intrinsic tests remain in predecessor evidence.
        """
        path = tmp_path / "store.db"
        store = self.make_store(path)
        with pytest.raises(TypeError):
            store.read("request")  # type: ignore[arg-type]
        with pytest.raises(TypeError):
            store.commit(b"commit")  # type: ignore[arg-type]
        assert not path.exists()
