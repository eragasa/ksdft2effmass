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

from ksdft2effmass.persistence import Commit, Revision, SQLiteAtomicRevisionStore

from .sqlite_revision_store_cases import SQLiteRevisionStoreFixture

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = SQLiteAtomicRevisionStore


class TestSQLiteAtomicRevisionStore(SQLiteRevisionStoreFixture):
    """Own local synthetic store evidence without retained instance state."""

    @pytest.mark.parametrize(
        "payload",
        [
            pytest.param(b"", id="empty_bytes"),
            pytest.param(b"\x00\xff\x80", id="arbitrary_binary"),
        ],
    )
    def test__SQLiteAtomicRevisionStore__commit_preserves_full_identity_and_payload(
        self, tmp_path: Path, payload: bytes
    ) -> None:
        """Evidence ID: SV-SQLITE-016

        Requirement: Accepted strings including NUL and surrogates remain exact
        BLOB identities.

        Method: Commit non-ASCII, NUL and unpaired surrogate identities and
        binary bytes.

        Oracle: Exact supplied public Commit, without Unicode normalization.

        Acceptance: Found and replay preserve all input fields and payload bytes.

        Interpretation: Failure detects SQL TEXT encoding or narrowing the
        accepted identity grammar.

        Limitations: No semantic interpretation of identities or bytes.
        """
        store = self.make_store(tmp_path / "store.db")
        commit = Commit(
            None,
            Revision(
                "s\x00é\ud800", "r\udfff", None, "schema\x00", "contenté", payload
            ),
            "key\ud800",
        )
        assert store.commit(commit).revision == commit.candidate
        assert (
            store.read(self.make_request(stream=commit.candidate.stream_id)).revision
            == commit.candidate
        )
        assert store.commit(commit).revision == commit.candidate
