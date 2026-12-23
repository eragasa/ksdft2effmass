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

import ast
import sys
from pathlib import Path

import pytest

import ksdft2effmass.persistence as persistence
from ksdft2effmass.persistence import AbstractAtomicRevisionStore

from .sqlite.sqlite_revision_store_cases import SQLiteRevisionStoreFixture

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]


class TestPersistencePackageExports(SQLiteRevisionStoreFixture):
    """Verify the persistence package surface and dependency boundary."""

    def test__init__exports(self, tmp_path: Path) -> None:
        """Evidence ID: SV-SQLITE-026

        Requirement: The concrete store adds exactly one supported export and
        no domain dependency.

        Method: Check public inventory, nominal ABC and static import roots.

        Oracle: Accepted persistence architecture and explicit supported name inventory.

        Acceptance: Exact exports, nominal membership, and standard-library/store-only
        imports.

        Interpretation: Failure detects scope expansion or dependency inversion.

        Limitations: Static imports do not prove all runtime behavior; behavioral
        tests are separate.
        """
        assert set(persistence.__all__) == {
            "AbstractAtomicRevisionStore",
            "Commit",
            "CommitResult",
            "CommitStatus",
            "Revision",
            "RevisionReadRequest",
            "RevisionReadResult",
            "RevisionReadStatus",
            "RevisionSelector",
            "StoreOperationalFailure",
            "SQLiteAtomicRevisionStore",
        }
        assert isinstance(
            self.make_store(tmp_path / "store.db"), AbstractAtomicRevisionStore
        )
        source = Path(persistence.__file__).parent / "sqlite.py"
        tree = ast.parse(source.read_text())
        roots = {
            alias.name.split(".")[0]
            for node in ast.walk(tree)
            if isinstance(node, ast.Import)
            for alias in node.names
        }
        absolute = {
            node.module.split(".")[0]
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom) and node.level == 0 and node.module
        }
        relative = {
            (node.level, node.module)
            for node in ast.walk(tree)
            if isinstance(node, ast.ImportFrom) and node.level
        }
        assert roots | absolute <= sys.stdlib_module_names
        assert relative == {(1, "store")}
