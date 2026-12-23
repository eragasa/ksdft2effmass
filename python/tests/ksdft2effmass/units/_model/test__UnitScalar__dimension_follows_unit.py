r"""Software verification of ``UnitScalar``.

Evidence profile: routine

Bounded artifact scope: exact scalar and unit invariants of the public unit value.

Facet and represented meaning

The module verifies finite built-in binary64 values with explicit closed unit identity.

Intrinsic and cross-object scope

``UnitScalar`` is the sole system under test. Conversion arithmetic, native records,
serialization, and scientific interpretation are excluded.

VVUQ and scientific exclusions

This is software verification using illustrative scalar values. It establishes no
physical result, conversion accuracy beyond the constructor contract, validation, or
uncertainty result.
"""

import pytest

from ksdft2effmass.units import PhysicalDimension, UnitIdentity, UnitScalar

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = UnitScalar


class TestUnitScalar:
    """Own software evidence for exact scalar and unit invariants."""

    def test__UnitScalar__dimension_follows_unit(self) -> None:
        """Evidence ID: SV-UNITS-UNIT-SCALAR-003

        Requirement: Unit identity determines one closed represented dimension.

        Acceptance: A bohr-valued scalar reports length without conversion.
        """
        scalar = SUT(-2.0, UnitIdentity.BOHR)

        assert scalar.dimension is PhysicalDimension.LENGTH
        assert scalar.value == -2.0
        assert scalar.unit is UnitIdentity.BOHR
