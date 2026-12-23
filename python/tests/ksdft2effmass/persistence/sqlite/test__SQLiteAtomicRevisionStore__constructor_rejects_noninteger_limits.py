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

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = SQLiteAtomicRevisionStore


class TestSQLiteAtomicRevisionStore:
    """Own local synthetic store evidence without retained instance state."""

    @pytest.mark.parametrize(
        "value",
        [
            pytest.param(True, id="boolean"),
            pytest.param("1", id="numeric_string"),
            pytest.param(1.0, id="float"),
        ],
    )
    def test__SQLiteAtomicRevisionStore__constructor_rejects_noninteger_limits(
        self, tmp_path: Path, value: bool | str | float
    ) -> None:
        """Evidence ID: SV-SQLITE-021

        Requirement: Numeric configuration accepts only built-in integers
        excluding bool.

        Method: Pass each wrong-type partition to both numeric slots.

        Oracle: Public semantic type contract without coercion.

        Acceptance: Each wrong type raises TypeError before database creation.

        Interpretation: Failure detects Boolean acceptance or implicit conversion.

        Limitations: Valid range boundaries have separate evidence.
        """
        path = tmp_path / "store.db"
        with pytest.raises(TypeError):
            SQLiteAtomicRevisionStore(path, busy_timeout_ms=value, max_payload_bytes=1)  # type: ignore[arg-type]
        with pytest.raises(TypeError):
            SQLiteAtomicRevisionStore(path, busy_timeout_ms=0, max_payload_bytes=value)  # type: ignore[arg-type]
        assert not path.exists()
