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

import pytest

from ksdft2effmass.units import METAL_UNIT_INVENTORY, MetalUnitInventory, UnitIdentity

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = MetalUnitInventory


class TestMetalUnitInventory:
    """Own cohesive software-verification evidence for ``MetalUnitInventory``."""

    def test__MetalUnitInventory__canonical_roles_match_metal(self) -> None:
        """Evidence ID: SV-UNIT-INVENTORY-001

        Requirement: The public inventory records every canonical LAMMPS ``metal``
        role without introducing integration defaults.

        Acceptance: The ordered role values equal the exact documented inventory.
        """
        inventory = METAL_UNIT_INVENTORY

        assert type(inventory) is SUT
        assert (
            inventory.mass_unit,
            inventory.distance_unit,
            inventory.time_unit,
            inventory.energy_unit,
            inventory.velocity_unit,
            inventory.force_unit,
            inventory.torque_unit,
            inventory.temperature_unit,
            inventory.pressure_unit,
            inventory.dynamic_viscosity_unit,
            inventory.charge_unit,
            inventory.dipole_unit,
            inventory.electric_field_unit,
            inventory.density_unit,
        ) == (
            UnitIdentity.GRAM_PER_MOLE,
            UnitIdentity.ANGSTROM,
            UnitIdentity.PICOSECOND,
            UnitIdentity.ELECTRON_VOLT,
            UnitIdentity.ANGSTROM_PER_PICOSECOND,
            UnitIdentity.ELECTRON_VOLT_PER_ANGSTROM,
            UnitIdentity.ELECTRON_VOLT,
            UnitIdentity.KELVIN,
            UnitIdentity.BAR,
            UnitIdentity.POISE,
            UnitIdentity.ELEMENTARY_CHARGE_MULTIPLE,
            UnitIdentity.ELEMENTARY_CHARGE_ANGSTROM,
            UnitIdentity.VOLT_PER_ANGSTROM,
            UnitIdentity.GRAM_PER_CENTIMETER_POWER_DIMENSION,
        )
