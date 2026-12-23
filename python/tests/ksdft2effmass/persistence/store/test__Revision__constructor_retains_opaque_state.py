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

from dataclasses import FrozenInstanceError

import pytest

from ksdft2effmass.persistence import Revision

from .store_contract_cases import make_revision

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]


class TestRevision:
    """Verify this backend-neutral Revision requirement."""

    def test__Revision__constructor_retains_opaque_state(self) -> None:
        """Evidence ID: SV-PS-001

        Requirement: A revision retains exact stream, revision, predecessor, schema,
        content, and immutable built-in payload bytes without domain interpretation.

        Method: Construct a first revision and attempt field reassignment.

        Oracle: The accepted shared-store contract defines these six exact fields and
        frozen DataObject semantics.

        Acceptance: Every field equals the supplied value and reassignment raises
        ``FrozenInstanceError``.

        Interpretation: Failure identifies identity, byte-preservation, or immutability
        drift.

        Limitations: Synthetic bytes establish no content-digest correctness.
        """
        revision = make_revision()
        assert revision == Revision(
            "stream.a", "revision.1", None, "schema.1", "content.1", b"x"
        )
        with pytest.raises(FrozenInstanceError):
            revision.payload = b"y"  # type: ignore[misc]
