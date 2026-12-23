"""Shared synthetic SQLite revision-store values and fault controls."""

from __future__ import annotations

import sqlite3
from pathlib import Path
from threading import Barrier
from typing import cast

import ksdft2effmass.persistence as persistence
from ksdft2effmass.persistence import (
    Commit,
    Revision,
    RevisionReadRequest,
    RevisionReadResult,
    RevisionReadStatus,
    RevisionSelector,
    SQLiteAtomicRevisionStore,
)

# Keep the authored SQL fixture and the installed-Python fault worker in place.
SQLITE_RESOURCES = (
    Path(__file__).resolve().parents[3]
    / "software_verification/ksdft2effmass/persistence/resources"
)


class SQLiteRevisionStoreFixture:
    """Construct scratch stores and their synthetic revisions."""

    @staticmethod
    def make_store(
        path: Path, *, timeout: int = 1000, cap: int = 1024
    ) -> SQLiteAtomicRevisionStore:
        return SQLiteAtomicRevisionStore(
            path, busy_timeout_ms=timeout, max_payload_bytes=cap
        )

    @staticmethod
    def make_commit(
        *,
        revision: str = "r1",
        predecessor: str | None = None,
        key: str = "k1",
        stream: str = "s",
        payload: bytes = b"\x00\xff",
    ) -> Commit:
        return Commit(
            predecessor,
            Revision(stream, revision, predecessor, "schema", "content", payload),
            key,
        )

    @staticmethod
    def make_request(
        revision: str | None = None, *, stream: str = "s"
    ) -> RevisionReadRequest:
        return RevisionReadRequest(
            "request",
            stream,
            RevisionSelector.LATEST
            if revision is None
            else RevisionSelector.EXPLICIT_REVISION,
            revision,
        )

    @staticmethod
    def execute_sql(path: Path, sql: str) -> None:
        with sqlite3.connect(path) as connection:
            connection.executescript(sql)

    @staticmethod
    def observe_count(path: Path) -> int:
        with sqlite3.connect(path) as connection:
            row = cast(
                tuple[int],
                connection.execute("SELECT count(*) FROM revisions").fetchone(),
            )
            return row[0]

    def make_fixture(self, path: Path) -> SQLiteAtomicRevisionStore:
        self.execute_sql(path, (SQLITE_RESOURCES / "sqlite-v1.sql").read_text())
        return self.make_store(path)

    @staticmethod
    def assert_corrupt_identities(
        result: RevisionReadResult, observed: tuple[tuple[str, str | None], ...]
    ) -> None:
        """Check one closed corrupt observation against explicit SQL-derived labels."""
        assert result.status is RevisionReadStatus.CORRUPT
        assert result.observed_identities == observed
        assert result.integrity_findings == ("Generic revision integrity failed.",)
        assert result.revision is None
        assert result.mismatched_fields == ()
        assert result.expected_identities == ()
        assert result.expectations_matched is None
        assert result.absence_observation is None

    @staticmethod
    def refuse_head_insert(
        connection: sqlite3.Connection,
        observed_counts: list[int],
        action: int,
        table: str | None,
        column: str | None,
        database: str | None,
        trigger: str | None,
    ) -> int:
        """Deny the head write only after observing the real uncommitted insertion."""
        if action == sqlite3.SQLITE_INSERT and table == "heads":
            row = cast(
                tuple[int],
                connection.execute("SELECT count(*) FROM revisions").fetchone(),
            )
            observed_counts.append(row[0])
            return sqlite3.SQLITE_DENY
        return sqlite3.SQLITE_OK

    @staticmethod
    def lose_acknowledgement(connection: sqlite3.Connection) -> None:
        connection.execute("COMMIT")
        raise sqlite3.OperationalError("sensitive path and payload must not escape")

    @staticmethod
    def interrupt_observation(connection: sqlite3.Connection, stream: str) -> None:
        raise sqlite3.OperationalError("sensitive observation")

    @staticmethod
    def close_with_failure(connection: sqlite3.Connection | None) -> str:
        if connection is not None:
            connection.close()
        return "connection_close_failed; established observation retained"

    @staticmethod
    def commit_at_barrier(
        path: Path, barrier: Barrier, commit: Commit
    ) -> persistence.CommitResult:
        barrier.wait(timeout=5)
        return SQLiteAtomicRevisionStore(
            path, busy_timeout_ms=5000, max_payload_bytes=1024
        ).commit(commit)
