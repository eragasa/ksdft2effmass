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

from ksdft2effmass.persistence import Revision

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]


class TestRevision:
    """Verify this backend-neutral Revision requirement."""

    def test__Revision__constructor_rejects_invalid_fields(self) -> None:
        """Evidence ID: SV-PS-002

        Requirement: Public revision fields reject semantic type errors, empty required
        identities, and a self-predecessor cycle.

        Method: Construct values violating each representative intrinsic partition.

        Oracle: Source documentation and exact Python type semantics define the
        exception taxonomy and self-predecessor prohibition.

        Acceptance: Wrong semantic types raise ``TypeError`` and invalid string
        relations raise ``ValueError``.

        Interpretation: Failure identifies coercion or weakened intrinsic closure.

        Limitations: Multi-revision graph consistency belongs to a concrete store.
        """
        with pytest.raises(TypeError, match="built-in str"):
            Revision(1, "r", None, "s", "c", b"")  # type: ignore[arg-type]
        with pytest.raises(TypeError, match="built-in bytes"):
            Revision("s", "r", None, "schema", "content", bytearray())  # type: ignore[arg-type]
        with pytest.raises(ValueError, match="must not be empty"):
            Revision("", "r", None, "schema", "content", b"")
        with pytest.raises(ValueError, match="must not name itself"):
            Revision("s", "r", "r", "schema", "content", b"")
