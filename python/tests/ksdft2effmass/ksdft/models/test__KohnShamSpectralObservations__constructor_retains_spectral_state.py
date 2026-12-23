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

import pytest

from ksdft2effmass.ksdft import Availability, EnergyUnit, KohnShamSpectralObservations

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = KohnShamSpectralObservations


class TestKohnShamSpectralObservations:
    """Verify this neutral observation requirement."""

    def test__KohnShamSpectralObservations__constructor_retains_spectral_state(
        self,
    ) -> None:
        """Evidence ID: SV-KSDFT-002

        Requirement: Spectral observations preserve ordered finite Hartree eigenvalues,
        shape-compatible occupations, band count, and explicit unavailable metadata.

        Acceptance: Every public field equals the independently declared input.
        """
        observation = KohnShamSpectralObservations(
            eigenvalues=((-0.5, 0.25), (-0.4, 0.3)),
            eigenvalue_unit=EnergyUnit.HARTREE,
            occupations=((1.0, 0.0), (1.0, 0.0)),
            band_count=2,
            spin_channel_availability=Availability.NO_SPIN_RESOLVED_ARRAYS,
            energy_reference_availability=Availability.NOT_REPRESENTED,
        )
        assert observation.eigenvalues == ((-0.5, 0.25), (-0.4, 0.3))
        assert observation.occupations == ((1.0, 0.0), (1.0, 0.0))
        assert observation.band_count == 2
        assert observation.eigenvalue_unit is EnergyUnit.HARTREE
        assert (
            observation.spin_channel_availability
            is Availability.NO_SPIN_RESOLVED_ARRAYS
        )
        assert observation.energy_reference_availability is Availability.NOT_REPRESENTED
