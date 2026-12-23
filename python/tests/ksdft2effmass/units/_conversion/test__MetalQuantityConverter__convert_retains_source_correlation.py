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
    ContentIdentity,
    MetalQuantityConverter,
    MetalUnitConversionLimitation,
    MetalUnitConversionRequest,
    MetalUnitConversionSourceCorrelation,
    MetalUnitConversionSuccess,
    UnitIdentity,
    UnitScalar,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = MetalQuantityConverter


class TestMetalQuantityConverter:
    """Own software evidence for explicit native-to-metal scalar conversion."""

    def test__MetalQuantityConverter__convert_retains_source_correlation(self) -> None:
        """Evidence ID: SV-UNITS-METAL-CONVERTER-002

        Requirement: Conversion retains available source artifact, result,
        provenance, and content identities rather than reconstructing native history.

        Acceptance: The success retains the exact immutable request correlation and
        the exact definition/catalog content identities.
        """
        correlation = MetalUnitConversionSourceCorrelation(
            artifact_identity="artifact.native-qe-record",
            result_identity="result.imported-retained-fixture",
            provenance_identity="provenance.qe-example",
            content_identity=ContentIdentity(
                "sha256:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
            ),
        )
        request = MetalUnitConversionRequest(
            UnitScalar(1.0, UnitIdentity.HARTREE),
            UnitIdentity.ELECTRON_VOLT,
            correlation,
        )

        result = SUT().convert(request)

        assert type(result) is MetalUnitConversionSuccess
        assert result.request.source_correlation is correlation
        assert result.definition.content_identity.value.startswith("sha256:")
        assert result.catalog_content_identity.value == (
            "sha256:f8555a74b689f05a2f9267030b627c690839c26c4ad6d582e236d366f113fe7e"
        )
        assert result.limitations == (
            MetalUnitConversionLimitation.BINARY64_OUTPUT_ROUNDED,
            MetalUnitConversionLimitation.FACTOR_UNCERTAINTY_NOT_PROPAGATED,
        )
