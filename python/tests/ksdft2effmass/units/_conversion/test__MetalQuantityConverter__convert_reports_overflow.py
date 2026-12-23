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

import sys

import pytest

from ksdft2effmass.units import (
    MetalQuantityConverter,
    MetalUnitConversionFailure,
    MetalUnitConversionFailureCode,
    MetalUnitConversionLimitation,
    MetalUnitConversionOutcome,
    MetalUnitConversionRequest,
    UnitIdentity,
    UnitScalar,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = MetalQuantityConverter


class TestMetalQuantityConverter:
    """Own software evidence for explicit native-to-metal scalar conversion."""

    def test__MetalQuantityConverter__convert_reports_overflow(self) -> None:
        """Evidence ID: SV-UNITS-METAL-CONVERTER-004

        Requirement: A finite exact decimal product outside binary64 range must not
        become a successful infinity.

        Acceptance: Maximum binary64 Hartree converts to a represented overflow that
        retains the selected definition and its limitations.
        """
        request = MetalUnitConversionRequest(
            UnitScalar(sys.float_info.max, UnitIdentity.HARTREE),
            UnitIdentity.ELECTRON_VOLT,
        )

        result = SUT().convert(request)

        assert type(result) is MetalUnitConversionFailure
        assert result.outcome is MetalUnitConversionOutcome.OVERFLOW
        assert result.code is MetalUnitConversionFailureCode.BINARY64_OVERFLOW
        assert result.definition is not None
        assert result.definition.identity == "hartree-to-electron-volt"
        assert result.limitations == (
            MetalUnitConversionLimitation.BINARY64_OUTPUT_ROUNDED,
            MetalUnitConversionLimitation.FACTOR_UNCERTAINTY_NOT_PROPAGATED,
        )
