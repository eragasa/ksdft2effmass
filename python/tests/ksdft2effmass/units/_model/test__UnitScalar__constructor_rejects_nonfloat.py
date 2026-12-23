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
            pytest.param(True, id="boolean_representation"),
            pytest.param(1, id="integer_representation"),
            pytest.param("1.0", id="numeric_text_representation"),
        ],
    )
    def test__UnitScalar__constructor_rejects_nonfloat(
        self, invalid_value: bool | int | str
    ) -> None:
        """Evidence ID: SV-UNITS-UNIT-SCALAR-001

        Requirement: Public unit scalars accept only an exact built-in ``float``.

        Acceptance: Boolean, integer, and numeric-string values raise ``TypeError``.
        """
        with pytest.raises(TypeError, match="built-in float"):
            SUT(
                invalid_value,  # type: ignore[arg-type]
                UnitIdentity.ELECTRON_VOLT,
            )
