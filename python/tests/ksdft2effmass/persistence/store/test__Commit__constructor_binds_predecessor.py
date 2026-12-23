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

from ksdft2effmass.persistence import Commit

from .store_contract_cases import make_revision

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]


class TestCommit:
    """Verify this backend-neutral Commit requirement."""

    def test__Commit__constructor_binds_predecessor(self) -> None:
        """Evidence ID: SV-PS-004

        Requirement: A commit binds one complete candidate to an expected current
        revision and idempotency identity, with candidate predecessor equal to expected.

        Method: Construct matching initial and successor commits and one stale binding.

        Oracle: The accepted compare-and-swap correlation invariant requires exact
        predecessor equality.

        Acceptance: Matching commits retain exact fields and the stale binding raises
        ``ValueError``.

        Interpretation: Failure identifies weakened compare-and-swap input closure.

        Limitations: Atomicity and replay behavior require a concrete implementation.
        """
        first = Commit(None, make_revision(), "idempotency.1")
        successor = Commit(
            "revision.0", make_revision(predecessor="revision.0"), "idempotency.2"
        )
        assert first.expected_revision_id is None
        assert successor.candidate.predecessor_revision_id == "revision.0"
        with pytest.raises(ValueError, match="must equal expected_revision_id"):
            Commit("revision.other", make_revision(), "idempotency.bad")
