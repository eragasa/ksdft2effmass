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
    MetalUnitConversionFailure,
    MetalUnitConversionFailureCode,
    MetalUnitConversionOutcome,
    MetalUnitConversionRequest,
    UnitIdentity,
    UnitScalar,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = MetalQuantityConverter


class TestMetalQuantityConverter:
    """Own software evidence for explicit native-to-metal scalar conversion."""

    def test__MetalQuantityConverter__convert_reports_unsupported_pair(self) -> None:
        """Evidence ID: SV-UNITS-METAL-CONVERTER-003

        Requirement: Unimplemented inverse, identity, or cross-dimension requests
        fail closed without unit inference or fabricated output.

        Acceptance: Angstrom-to-bohr returns the exact unsupported failure and no
        conversion definition.
        """
        request = MetalUnitConversionRequest(
            UnitScalar(1.0, UnitIdentity.ANGSTROM), UnitIdentity.BOHR
        )

        result = SUT().convert(request)

        assert type(result) is MetalUnitConversionFailure
        assert result.outcome is MetalUnitConversionOutcome.UNSUPPORTED
        assert result.code is MetalUnitConversionFailureCode.UNSUPPORTED_UNIT_PAIR
        assert result.definition is None
        assert result.request is request
        assert result.limitations == ()
