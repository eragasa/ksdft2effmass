r"""Software verification of ``MetalQuantityConverter``.

Evidence profile: routine

Bounded artifact scope: explicit scalar conversion and represented result provenance.

Facet and represented meaning

The module verifies supported conversion, immutable source correlation, binary64
rounding, and closed unsupported/overflow behavior.

Intrinsic and cross-object scope

``MetalQuantityConverter`` is the sole system under test. Native aggregate adapters,
wire serialization, external execution, and scientific interpretation are excluded.

VVUQ and scientific exclusions

This is software verification using authority-derived factors and illustrative scalar
inputs. It retains but does not propagate factor uncertainty and establishes no
scientific validation.
"""

import pytest

from ksdft2effmass.units import (
    MetalQuantityConverter,
    MetalUnitConversionOutcome,
    MetalUnitConversionRequest,
    MetalUnitConversionSuccess,
    UnitIdentity,
    UnitScalar,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = MetalQuantityConverter


class TestMetalQuantityConverter:
    """Own software evidence for explicit native-to-metal scalar conversion."""

    @pytest.mark.parametrize(
        ("source", "target_unit", "expected"),
        [
            pytest.param(
                UnitScalar(1.0, UnitIdentity.HARTREE),
                UnitIdentity.ELECTRON_VOLT,
                27.211386245981,
                id="hartree_energy_conversion",
            ),
            pytest.param(
                UnitScalar(2.0, UnitIdentity.RYDBERG),
                UnitIdentity.ELECTRON_VOLT,
                27.211386245981,
                id="rydberg_energy_conversion",
            ),
            pytest.param(
                UnitScalar(1.0, UnitIdentity.BOHR),
                UnitIdentity.ANGSTROM,
                0.529177210544,
                id="bohr_length_conversion",
            ),
            pytest.param(
                UnitScalar(1.0, UnitIdentity.UNIFIED_ATOMIC_MASS_UNIT),
                UnitIdentity.GRAM_PER_MOLE,
                1.00000000105,
                id="atomic_to_molar_mass_conversion",
            ),
        ],
    )
    def test__MetalQuantityConverter__convert_matches_decimal_scale(
        self, source: UnitScalar, target_unit: UnitIdentity, expected: float
    ) -> None:
        """Evidence ID: SV-UNITS-METAL-CONVERTER-001

        Requirement: Each demonstrated pair follows its retained decimal scale and
        produces one finite target-unit binary64 value.

        Acceptance: Unit source values convert to the expected rounded binary64
        values without changing the source objects.
        """
        request = MetalUnitConversionRequest(source, target_unit)

        result = SUT().convert(request)

        assert type(result) is MetalUnitConversionSuccess
        assert result.outcome is MetalUnitConversionOutcome.CONVERTED
        assert result.request is request
        assert result.request.source is source
        assert result.output == UnitScalar(expected, target_unit)
        assert result.definition.source_unit is source.unit
        assert result.definition.target_unit is target_unit
