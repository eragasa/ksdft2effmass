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

from ksdft2effmass.persistence import RevisionReadStatus, SQLiteAtomicRevisionStore

from .sqlite_revision_store_cases import SQLiteRevisionStoreFixture

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = SQLiteAtomicRevisionStore


class TestSQLiteAtomicRevisionStore(SQLiteRevisionStoreFixture):
    """Own local synthetic store evidence without retained instance state."""

    def test__SQLiteAtomicRevisionStore__constructor_is_immutable_and_effect_free(
        self, tmp_path: Path
    ) -> None:
        """Evidence ID: SV-SQLITE-020

        Requirement: Explicit configuration is immutable and constructor
        performs no I/O.

        Method: Construct, attempt mutation, then perform a first read.

        Oracle: Frozen dataclass semantics and documented read-side bootstrap boundary.

        Acceptance: Constructor creates nothing, mutation fails, first read initializes
        the file and returns absence.

        Interpretation: Failure detects hidden mutable configuration or
        constructor effects.

        Limitations: Runtime scratch only; no path discovery or parent creation.
        """
        path = tmp_path / "store.db"
        store = self.make_store(path)
        assert not path.exists()
        with pytest.raises(FrozenInstanceError):
            store.busy_timeout_ms = 5  # type: ignore[misc]
        assert store.read(self.make_request()).status is RevisionReadStatus.ABSENT
        assert path.exists()
