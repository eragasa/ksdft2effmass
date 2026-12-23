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

from ksdft2effmass.persistence import RevisionReadRequest, RevisionSelector

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]


class TestRevisionReadRequest:
    """Verify this backend-neutral RevisionReadRequest requirement."""

    def test__RevisionReadRequest__constructor_enforces_selector(self) -> None:
        """Evidence ID: SV-PS-003

        Requirement: Latest reads prohibit explicit addresses and expectations, while
        explicit reads require a revision and accept only an absent or complete
        reconciliation group.

        Method: Construct valid latest, explicit, and no-predecessor reconciliation
        requests, then representative prohibited combinations.

        Oracle: The accepted selector table and all-or-none expectation rule provide the
        exact expected combinations.

        Acceptance: Valid requests preserve their discriminants and invalid combinations
        raise ``ValueError``.

        Interpretation: Failure identifies ambient-discovery or partial-reconciliation
        contract drift.

        Limitations: Request execution is not exercised.
        """
        latest = RevisionReadRequest(
            "request.latest", "stream.a", RevisionSelector.LATEST
        )
        explicit = RevisionReadRequest(
            "request.exact",
            "stream.a",
            RevisionSelector.EXPLICIT_REVISION,
            "revision.1",
        )
        reconcile = RevisionReadRequest(
            "request.reconcile",
            "stream.a",
            RevisionSelector.EXPLICIT_REVISION,
            "revision.1",
            None,
            "schema.1",
            "content.1",
            "idempotency.1",
        )
        assert latest.has_reconciliation_expectations is False
        assert explicit.has_reconciliation_expectations is False
        assert reconcile.has_reconciliation_expectations is True
        assert reconcile.expected_predecessor_revision_id is None
        with pytest.raises(ValueError, match="latest reads prohibit"):
            RevisionReadRequest(
                "request.bad", "stream.a", RevisionSelector.LATEST, "revision.1"
            )
        with pytest.raises(ValueError, match="require revision_id"):
            RevisionReadRequest(
                "request.bad", "stream.a", RevisionSelector.EXPLICIT_REVISION
            )
        with pytest.raises(ValueError, match="must be complete"):
            RevisionReadRequest(
                "request.bad",
                "stream.a",
                RevisionSelector.EXPLICIT_REVISION,
                "revision.1",
                None,
                "schema.1",
            )
        with pytest.raises(ValueError, match="must be complete"):
            RevisionReadRequest(
                "request.bad",
                "stream.a",
                RevisionSelector.EXPLICIT_REVISION,
                "revision.1",
                "revision.0",
            )
