r"""Software verification of ksdft2effmass.persistence public store contract.

Evidence profile: claim_bearing

Bounded artifact scope: ``ksdft2effmass.persistence`` public store contract.

Facet and represented meaning

The module verifies immutable revisions, exact read selectors and expectations,
compare-and-swap commits, closed result variants, and the nominal store ABC.

Intrinsic and cross-object scope

The artifact owner is the complete public ``persistence.store`` contract. Tests use
accepted architecture prose and exact Python type semantics as independent oracles;
no concrete storage implementation is exercised.

VVUQ and scientific exclusions

Passing establishes software-contract behavior only. It does not establish durable
storage, SQLite behavior, domain validity, numerical verification, scientific
validation, uncertainty quantification, or human acceptance.
"""

import pytest

import ksdft2effmass.persistence as persistence_api
from ksdft2effmass.persistence import (
    AbstractAtomicRevisionStore,
    Commit,
    CommitResult,
    RevisionReadRequest,
    RevisionReadResult,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]


class TestAbstractAtomicRevisionStore:
    """Verify this backend-neutral AbstractAtomicRevisionStore requirement."""

    def test__AbstractAtomicRevisionStore__requires_nominal_inheritance(self) -> None:
        """Evidence ID: SV-PS-007

        Requirement: ``AbstractAtomicRevisionStore`` requires explicit nominal
        inheritance and complete read and commit operations.

        Method: Compare a nominal implementation with a structural lookalike.

        Oracle: Explicit ABC membership is independent of attribute spelling.

        Acceptance: The nominal implementation satisfies ``isinstance`` and the
        lookalike does not.

        Interpretation: Structural similarity grants no persistence authority.

        Limitations: This does not exercise durable storage behavior.
        """

        class CompleteStore(AbstractAtomicRevisionStore):
            def read(self, request: RevisionReadRequest) -> RevisionReadResult:
                raise NotImplementedError

            def commit(self, commit: Commit) -> CommitResult:
                raise NotImplementedError

        class StoreLookalike:
            def read(self, request: RevisionReadRequest) -> RevisionReadResult:
                raise NotImplementedError

            def commit(self, commit: Commit) -> CommitResult:
                raise NotImplementedError

        assert isinstance(CompleteStore(), AbstractAtomicRevisionStore)
        assert not isinstance(StoreLookalike(), AbstractAtomicRevisionStore)
        assert not hasattr(persistence_api, "AtomicRevisionStore")
