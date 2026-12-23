"""Construct synthetic values shared by backend-neutral store tests."""

from ksdft2effmass.persistence import Revision, StoreOperationalFailure


def make_revision(*, predecessor: str | None = None) -> Revision:
    """Return one synthetic opaque revision used by contract examples.

    Evidence ID: Helper owns no identifier.

    Requirement: Support store-contract evidence without an independent claim.

    Method: Construct one explicit public revision.

    Oracle: Consuming tests own all expected values.

    Acceptance: Return the declared immutable revision.

    Interpretation: Failure blocks the consuming evidence owners.

    Limitations: This helper establishes no independent evidence.
    """
    return Revision(
        "stream.a", "revision.1", predecessor, "schema.1", "content.1", b"x"
    )


def make_failure() -> StoreOperationalFailure:
    """Return one sanitized synthetic operational failure.

    Evidence ID: Helper owns no identifier.

    Requirement: Support failure-variant evidence without an independent claim.

    Method: Construct one explicit public failure.

    Oracle: Consuming tests own all expected values.

    Acceptance: Return the declared immutable failure.

    Interpretation: Failure blocks the consuming evidence owners.

    Limitations: This helper establishes no independent evidence.
    """
    return StoreOperationalFailure(
        "failure.1",
        "read.observe",
        "store.memory.1",
        "io",
        "readable",
        "unavailable",
        "sanitized",
        None,
        "no presence or absence claim",
    )
