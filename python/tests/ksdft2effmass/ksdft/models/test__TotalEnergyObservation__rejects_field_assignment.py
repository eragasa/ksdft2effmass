r"""Software verification of representation-neutral Kohn--Sham observations.

Evidence profile: routine

Bounded artifact scope: public neutral Kohn--Sham observation package contract.

Facet and represented meaning

The artifact represents ordered finite Kohn--Sham spectral and total-energy values
with explicit units and unavailable metadata states.

Intrinsic and cross-object scope

Intrinsic construction, exact represented state, numeric rejection, immutability,
and public exports are covered; aggregate compatibility is excluded.

VVUQ and scientific exclusions

These tests establish software behavior only, not many-body interpretation,
numerical verification, scientific validation, or uncertainty quantification.
"""

from __future__ import annotations

from dataclasses import FrozenInstanceError

import pytest

from ksdft2effmass.ksdft import Availability, EnergyUnit, TotalEnergyObservation

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = TotalEnergyObservation


class TestTotalEnergyObservation:
    """Verify this neutral observation requirement."""

    def test__TotalEnergyObservation__rejects_field_assignment(self) -> None:
        """Evidence ID: SV-KSDFT-004

        Requirement: Neutral observation records are immutable through ordinary field
        assignment.

        Acceptance: Assignment raises ``FrozenInstanceError`` and state is unchanged.
        """
        energy = TotalEnergyObservation(
            -1.0, EnergyUnit.HARTREE, Availability.NOT_REPRESENTED
        )
        with pytest.raises(FrozenInstanceError):
            energy.value = 0.0  # type: ignore[misc]
        assert energy.value == -1.0
