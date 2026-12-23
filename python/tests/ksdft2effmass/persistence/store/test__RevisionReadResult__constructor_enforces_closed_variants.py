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

from ksdft2effmass.persistence import (
    RevisionReadResult,
    RevisionReadStatus,
    RevisionSelector,
)

from .store_contract_cases import make_failure, make_revision

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]


class ReadResultCommon(TypedDict):
    """Type the common synthetic read-result constructor fields."""

    result_id: str
    request_id: str
    stream_id: str
    selector: RevisionSelector
    store_implementation_id: str
    store_version_id: str
    diagnostics: tuple[str, ...]
    claim_boundary: str


class TestRevisionReadResult:
    """Verify this backend-neutral RevisionReadResult requirement."""

    def test__RevisionReadResult__constructor_enforces_closed_variants(self) -> None:
        """Evidence ID: SV-PS-005

        Requirement: Read results enforce the seven closed variants and only ``found``
        carries a revision.

        Method: Construct representative found, mismatch, and indeterminate results and
        prohibited variant-field combinations.

        Oracle: The accepted read-result status table fixes required and prohibited
        fields.

        Acceptance: Valid variants retain their evidence; missing or prohibited fields
        and a false found expectation confirmation raise ``ValueError``.

        Interpretation: Failure identifies fabricated revision or variant leakage.

        Limitations: Findings are synthetic and establish no actual store observation.
        """
        common: ReadResultCommon = {
            "result_id": "result.1",
            "request_id": "request.1",
            "stream_id": "stream.a",
            "selector": RevisionSelector.EXPLICIT_REVISION,
            "store_implementation_id": "store.memory",
            "store_version_id": "1",
            "diagnostics": (),
            "claim_boundary": "software observation only",
        }
        found = RevisionReadResult(
            **common,
            status=RevisionReadStatus.FOUND,
            revision=make_revision(),
            expectations_matched=True,
        )
        absent = RevisionReadResult(
            **common,
            status=RevisionReadStatus.ABSENT,
            requested_revision_id="revision.1",
            absence_observation="consistent read found no address",
        )
        expected = (
            ("content_id", "content.1"),
            ("idempotency_id", "idempotency.1"),
            ("predecessor_revision_id", None),
            ("schema_id", "schema.1"),
        )
        mismatch = RevisionReadResult(
            **common,
            status=RevisionReadStatus.MISMATCH,
            requested_revision_id="revision.1",
            expected_identities=expected,
            observed_identities=(("content_id", "content.2"),),
            mismatched_fields=("content_id",),
        )
        incompatible = RevisionReadResult(
            **common,
            status=RevisionReadStatus.INCOMPATIBLE,
            unsupported_version_ids=("envelope.2",),
            compatibility_finding="envelope version unsupported",
        )
        corrupt = RevisionReadResult(
            **common,
            status=RevisionReadStatus.CORRUPT,
            integrity_findings=("content identity differs",),
        )
        indeterminate = RevisionReadResult(
            **common, status=RevisionReadStatus.INDETERMINATE, failure=make_failure()
        )
        error = RevisionReadResult(
            **common, status=RevisionReadStatus.ERROR, failure=make_failure()
        )
        assert found.revision == make_revision()
        assert absent.revision is None
        assert mismatch.revision is None
        assert incompatible.unsupported_version_ids == ("envelope.2",)
        assert corrupt.integrity_findings == ("content identity differs",)
        assert indeterminate.failure == make_failure()
        assert error.failure == make_failure()
        with pytest.raises(ValueError, match="absent requires absence"):
            RevisionReadResult(
                **common,
                status=RevisionReadStatus.ABSENT,
                requested_revision_id="revision.1",
            )
        with pytest.raises(ValueError, match="requires requested_revision_id"):
            RevisionReadResult(
                **common,
                status=RevisionReadStatus.ABSENT,
                absence_observation="consistent read found no address",
            )
        with pytest.raises(ValueError, match="prohibits revision"):
            RevisionReadResult(
                **common,
                status=RevisionReadStatus.ABSENT,
                revision=make_revision(),
                requested_revision_id="revision.1",
                absence_observation="consistent read found no address",
            )
        with pytest.raises(ValueError, match="complete expected generic identity set"):
            RevisionReadResult(
                **common,
                status=RevisionReadStatus.MISMATCH,
                requested_revision_id="revision.1",
                expected_identities=(("content_id", "content.1"),),
                observed_identities=(("content_id", "content.2"),),
                mismatched_fields=("content_id",),
            )
        with pytest.raises(ValueError, match="must equal mismatched_fields"):
            RevisionReadResult(
                **common,
                status=RevisionReadStatus.MISMATCH,
                requested_revision_id="revision.1",
                expected_identities=expected,
                observed_identities=(("schema_id", "schema.2"),),
                mismatched_fields=("content_id",),
            )
        with pytest.raises(ValueError, match="cannot report failed"):
            RevisionReadResult(
                **common,
                status=RevisionReadStatus.FOUND,
                revision=make_revision(),
                expectations_matched=False,
            )
