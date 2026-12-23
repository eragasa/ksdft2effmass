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
        "timeout,cap",
        [
            pytest.param(-1, 1, id="negative_timeout"),
            pytest.param(2147483648, 1, id="timeout_overflow"),
            pytest.param(0, 0, id="zero_payload_cap"),
            pytest.param(0, 2147483648, id="payload_cap_overflow"),
        ],
    )
    def test__SQLiteAtomicRevisionStore__constructor_rejects_out_of_range_limits(
        self, tmp_path: Path, timeout: int, cap: int
    ) -> None:
        """Evidence ID: SV-SQLITE-022

        Requirement: Configuration integers remain within explicit finite limits.

        Method: Supply each invalid range boundary.

        Oracle: Millisecond and byte ranges from the constructor contract.

        Acceptance: ValueError and no database file.

        Interpretation: Failure detects overflow or unsupported resource policy.

        Limitations: No large payload is allocated by these constructor tests.
        """
        path = tmp_path / "store.db"
        with pytest.raises(ValueError):
            SQLiteAtomicRevisionStore(
                path, busy_timeout_ms=timeout, max_payload_bytes=cap
            )
        assert not path.exists()
