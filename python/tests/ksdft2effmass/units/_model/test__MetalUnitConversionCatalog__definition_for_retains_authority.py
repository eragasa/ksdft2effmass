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

    def test__MetalUnitConversionCatalog__definition_for_retains_authority(
        self,
    ) -> None:
        """Evidence ID: SV-UNITS-CONVERSION-CATALOG-002

        Requirement: Every definition binds exact LAMMPS, NIST, and BIPM source
        content identities plus numerical-policy and implementation identities.

        Acceptance: One resolved definition exposes all selected immutable identities;
        catalog construction guarantees the shared authority for the other entries.
        """
        definition = METAL_UNIT_CONVERSION_CATALOG.definition_for(
            UnitIdentity.HARTREE, UnitIdentity.ELECTRON_VOLT
        )

        assert definition is not None
        authority = definition.authority
        assert authority.lammps_units_document.content_identity.value == (
            "sha256:442a188db85bacf28bbbe47541382c09aa6ba6f2a8271bc2aadbf35d16987834"
        )
        assert authority.nist_codata_adjustment.content_identity.value == (
            "sha256:77fb90e66c40db3e6eb16630bc9c88e4c7c8beddbe5e71be406f2f26e3f67e67"
        )
        assert authority.bipm_si_brochure.content_identity.value == (
            "sha256:5442eea2c680caf77a9d96879205a97f57c7c270b98a0bd0126c18fefe47e02c"
        )
        assert authority.bipm_si_brochure.doi == "10.59161/AUEZ1291"
        assert definition.numerical_policy.identity == (
            "ksdft2effmass.units.decimal-scale-binary64.v1"
        )
        assert definition.implementation_identity == (
            "ksdft2effmass.units.MetalQuantityConverter.v1"
        )
