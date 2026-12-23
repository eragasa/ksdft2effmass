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

    def test__SQLiteAtomicRevisionStore__constructor_requires_absolute_path(
        self, tmp_path: Path
    ) -> None:
        """Evidence ID: SV-SQLITE-023

        Requirement: Path configuration is explicit filesystem selection, not
        URI or memory.

        Method: Pass a string and a relative memory-style Path.

        Oracle: pathlib concrete absolute-path contract.

        Acceptance: Wrong type raises TypeError, relative Path raises ValueError;
        upper numeric boundary constructs without I/O.

        Interpretation: Failure detects implicit database selection or path coercion.

        Limitations: Absolute filenames resembling URI text remain ordinary files.
        """
        with pytest.raises(TypeError):
            SQLiteAtomicRevisionStore(
                "file:memory?mode=memory",  # type: ignore[arg-type]
                busy_timeout_ms=0,
                max_payload_bytes=1,
            )
        with pytest.raises(ValueError):
            self.make_store(Path(":memory:"))
        path = tmp_path / "store.db"
        SQLiteAtomicRevisionStore(
            path, busy_timeout_ms=2147483647, max_payload_bytes=2147483647
        )
        assert not path.exists()
