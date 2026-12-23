r"""Software verification of ``MetalUnitInventory``.

Evidence profile: routine

Bounded artifact scope: exact canonical metal-unit roles and pinned authority identity.

Facet and represented meaning

The module verifies the immutable role-to-unit inventory and its source provenance.

Intrinsic and cross-object scope

``MetalUnitInventory`` is the sole system under test. Conversion arithmetic, native
records, serialization, and external authority retrieval are excluded.

VVUQ and scientific exclusions

This is structural software verification. It does not execute LAMMPS, authorize
undeclared conversions, establish conversion accuracy, or provide scientific
validation or uncertainty quantification.
"""

from dataclasses import replace
from hashlib import sha256

import pytest

from ksdft2effmass.units import METAL_UNIT_INVENTORY, MetalUnitInventory, UnitIdentity

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = MetalUnitInventory


class TestMetalUnitInventory:
    """Own cohesive software-verification evidence for ``MetalUnitInventory``."""

    def test__MetalUnitInventory__constructor_preserves_pinned_inventory(
        self,
    ) -> None:
        """Evidence ID: SV-UNIT-INVENTORY-002

        Requirement: The inventory carries stable versioned content and exact pinned
        authority identities, and each role is fail-closed.

        Acceptance: Identity, version, inventory hash, LAMMPS version and LAMMPS hash
        agree exactly; assigning a distance unit to the mass role is rejected.
        """
        inventory = METAL_UNIT_INVENTORY

        assert inventory.identity == "ksdft2effmass.units.metal-canonical-inventory"
        assert inventory.version == 1
        preimage = (
            "v1|ksdft2effmass.units.metal-canonical-inventory|1|gram_per_mole|"
            "angstrom|picosecond|electron_volt|angstrom_per_picosecond|"
            "electron_volt_per_angstrom|electron_volt|kelvin|bar|poise|"
            "elementary_charge_multiple|elementary_charge_angstrom|"
            "volt_per_angstrom|gram_per_centimeter^dimension|"
            "442a188db85bacf28bbbe47541382c09aa6ba6f2a8271bc2aadbf35d16987834"
        )
        assert inventory.content_identity.value == (
            "sha256:a6c80626e92f510b17bae0a2d3854624b796c5abdd62409b5993fad33db53120"
        )
        assert f"sha256:{sha256(preimage.encode('utf-8')).hexdigest()}" == (
            inventory.content_identity.value
        )
        assert inventory.authority.version == (
            "stable_22Jul2025_update6@9c5ab448c78a14fd534619622162ba418d6a1fb1"
        )
        assert inventory.authority.content_identity.value == (
            "sha256:442a188db85bacf28bbbe47541382c09aa6ba6f2a8271bc2aadbf35d16987834"
        )
        with pytest.raises(ValueError, match="mass_unit must be gram_per_mole"):
            replace(inventory, mass_unit=UnitIdentity.ANGSTROM)
