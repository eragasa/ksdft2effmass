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

from typing import TypedDict

import pytest

from ksdft2effmass.persistence import CommitResult, CommitStatus

from .store_contract_cases import make_failure, make_revision

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]


class CommitResultCommon(TypedDict):
    """Type the common synthetic commit-result constructor fields."""

    result_id: str
    idempotency_id: str
    stream_id: str
    store_implementation_id: str
    store_version_id: str
    diagnostics: tuple[str, ...]
    claim_boundary: str


class TestCommitResult:
    """Verify this backend-neutral CommitResult requirement."""

    def test__CommitResult__constructor_enforces_closed_variants(self) -> None:
        """Evidence ID: SV-PS-006

        Requirement: Commit results represent exactly committed, conflict,
        indeterminate, or error; only committed contains a revision.

        Method: Construct one value per variant and representative missing or leaking
        variant fields.

        Oracle: The accepted commit-result closure defines exact presence semantics.

        Acceptance: Four valid variants construct; malformed variants raise
        ``ValueError``.

        Interpretation: Failure identifies guessed commit state or closed-variant drift.

        Limitations: No concrete acknowledgement or reconciliation is performed.
        """
        common: CommitResultCommon = {
            "result_id": "result.1",
            "idempotency_id": "idempotency.1",
            "stream_id": "stream.a",
            "store_implementation_id": "store.memory",
            "store_version_id": "1",
            "diagnostics": (),
            "claim_boundary": "software observation only",
        }
        committed = CommitResult(
            **common, status=CommitStatus.COMMITTED, revision=make_revision()
        )
        conflict = CommitResult(
            **common,
            status=CommitStatus.CONFLICT,
            conflict_code="compare_and_swap",
            expected_revision_id="revision.0",
            observed_revision_id="revision.other",
        )
        indeterminate = CommitResult(
            **common, status=CommitStatus.INDETERMINATE, failure=make_failure()
        )
        error = CommitResult(
            **common, status=CommitStatus.ERROR, failure=make_failure()
        )
        assert committed.revision == make_revision()
        assert conflict.conflict_code == "compare_and_swap"
        assert indeterminate.revision is None
        assert error.failure == make_failure()
        with pytest.raises(ValueError, match="committed requires revision"):
            CommitResult(**common, status=CommitStatus.COMMITTED)
        with pytest.raises(ValueError, match="conflict requires conflict_code"):
            CommitResult(**common, status=CommitStatus.CONFLICT)
