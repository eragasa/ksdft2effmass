r"""Software verification of ``MetalUnitConversionCatalog``.

Evidence profile: routine

Bounded artifact scope: the exact authorized native-to-metal definition catalog.

Facet and represented meaning

The module verifies closed pair lookup, factors, uncertainties, and pinned authority
content identities implemented from the owning architecture page.

Intrinsic and cross-object scope

``MetalUnitConversionCatalog`` is the sole system under test. Conversion execution,
aggregate-record normalization, serialization, and external calculation are excluded.

VVUQ and scientific exclusions

This is contract verification against retained authority values. It does not establish
scientific validation or propagate conversion-factor uncertainty.
"""

import pytest

from ksdft2effmass.units import (
    METAL_UNIT_CONVERSION_CATALOG,
    MetalUnitConversionCatalog,
    UnitIdentity,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = MetalUnitConversionCatalog


class TestMetalUnitConversionCatalog:
    """Own software evidence for the exact version-1 conversion definitions."""

    def test__MetalUnitConversionCatalog__definition_for_returns_none(self) -> None:
        """Evidence ID: SV-UNITS-CONVERSION-CATALOG-003

        Requirement: The catalog does not infer inverse or identity conversions.

        Acceptance: Angstrom-to-bohr lookup returns ``None``.
        """
        definition = METAL_UNIT_CONVERSION_CATALOG.definition_for(
            UnitIdentity.ANGSTROM, UnitIdentity.BOHR
        )

        assert definition is None
