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

import selectors
import subprocess
import sys
from pathlib import Path

import pytest

from ksdft2effmass.persistence import CommitStatus, SQLiteAtomicRevisionStore

from .sqlite_revision_store_cases import SQLITE_RESOURCES, SQLiteRevisionStoreFixture

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = SQLiteAtomicRevisionStore


class TestSQLiteAtomicRevisionStore(SQLiteRevisionStoreFixture):
    """Own local synthetic store evidence without retained instance state."""

    @pytest.mark.parametrize(
        "phase",
        [
            pytest.param("before", id="termination_before_commit"),
            pytest.param("after", id="termination_after_commit"),
        ],
    )
    def test__SQLiteAtomicRevisionStore__commit_survives_process_termination(
        self, tmp_path: Path, phase: str
    ) -> None:
        """Evidence ID: SV-SQLITE-009

        Requirement: Process loss around COMMIT leaves either complete old or new state.

        Method: Terminate an installed-Python fixture after its explicit
        boundary signal.

        Oracle: Fresh connection state and independently counted revisions.

        Acceptance: Before COMMIT retains only original; after COMMIT has complete
        successor and exact replay adds nothing.

        Interpretation: Failure detects partial revisions or lost committed state.

        Limitations: OS process termination, not power-loss or scientific execution.
        """
        path = tmp_path / "store.db"
        assert (
            self.make_store(path).commit(self.make_commit()).status
            is CommitStatus.COMMITTED
        )
        worker = SQLITE_RESOURCES / "sqlite_fault_worker.py"
        process = subprocess.Popen(
            [sys.executable, str(worker), str(path), phase],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        try:
            assert process.stdout is not None
            with selectors.DefaultSelector() as selector:
                selector.register(process.stdout, selectors.EVENT_READ)
                assert selector.select(timeout=10), "fixture did not reach boundary"
            assert process.stdout.readline().strip() == phase
        finally:
            process.terminate()
            process.communicate(timeout=10)
        store = self.make_store(path)
        expected = (
            self.make_commit()
            if phase == "before"
            else self.make_commit(
                revision="r2", predecessor="r1", key="k2", payload=b"next"
            )
        )
        assert store.read(self.make_request()).revision == expected.candidate
        assert self.observe_count(path) == (1 if phase == "before" else 2)
        replay = store.commit(expected)
        assert replay.status is CommitStatus.COMMITTED
        assert self.observe_count(path) == (1 if phase == "before" else 2)
