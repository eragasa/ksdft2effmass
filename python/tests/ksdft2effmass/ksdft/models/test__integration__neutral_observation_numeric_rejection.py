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

import math

import pytest

from ksdft2effmass.ksdft import (
    Availability,
    EnergyUnit,
    KohnShamSpectralObservations,
    TotalEnergyObservation,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]


class TestNeutralObservationNumericBoundary:
    """Verify this neutral observation requirement."""

    def test__integration__neutral_observation_numeric_rejection(self) -> None:
        """Evidence ID: SV-KSDFT-003

        Requirement: Public numeric boundaries reject booleans and numeric strings as
        wrong semantic types and reject nonfinite built-in floats as invalid values.

        Acceptance: Wrong types raise ``TypeError`` and nonfinite floats raise
        ``ValueError``.
        """
        with pytest.raises(TypeError):
            KohnShamSpectralObservations(
                eigenvalues=((-0.5,),),
                eigenvalue_unit=EnergyUnit.HARTREE,
                occupations=((1.0,),),
                band_count=True,
                spin_channel_availability=Availability.NO_SPIN_RESOLVED_ARRAYS,
                energy_reference_availability=Availability.NOT_REPRESENTED,
            )
        with pytest.raises(TypeError):
            TotalEnergyObservation(
                "-1.0",  # type: ignore[arg-type]
                EnergyUnit.HARTREE,
                Availability.NOT_REPRESENTED,
            )
        with pytest.raises(ValueError):
            TotalEnergyObservation(
                math.nan,
                EnergyUnit.HARTREE,
                Availability.NOT_REPRESENTED,
            )
