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

from ksdft2effmass.units import UnitIdentity, UnitScalar

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = UnitScalar


class TestUnitScalar:
    """Own software evidence for exact scalar and unit invariants."""

    @pytest.mark.parametrize(
        "invalid_value",
        [
            pytest.param(float("nan"), id="not_a_number_representation"),
            pytest.param(float("inf"), id="positive_nonfinite_representation"),
            pytest.param(float("-inf"), id="negative_nonfinite_representation"),
        ],
    )
    def test__UnitScalar__constructor_rejects_nonfinite(
        self, invalid_value: float
    ) -> None:
        """Evidence ID: SV-UNITS-UNIT-SCALAR-002

        Requirement: A represented unit scalar is finite.

        Acceptance: NaN and either infinity raise ``ValueError`` naming finiteness.
        """
        with pytest.raises(ValueError, match="finite"):
            SUT(invalid_value, UnitIdentity.ELECTRON_VOLT)
