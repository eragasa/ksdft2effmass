"""Software verification of the band comparison floating-point range limit.

Evidence profile: routine

Bounded artifact scope: a caller-aligned synthetic one-point, one-band comparison.
The two finite values are range controls, not physical energies.
"""

import sys

import pytest

from ksdft2effmass.analysis.band_comparison import (
    BandComparisonSpecification,
    BandEnergyUnit,
    BandStructureComparator,
    BandStructureObservation,
    BandStructureObservationIdentity,
    DftBackend,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = BandStructureComparator


class TestBandStructureComparator:
    """Own rejection of an unrepresentable comparison maximum."""

    @staticmethod
    def observation(backend: DftBackend, eigenvalue: float) -> BandStructureObservation:
        """Supply one synthetic eigenvalue with matching declaration fields."""
        return BandStructureObservation(
            BandStructureObservationIdentity(backend.value),
            f"{backend.value}:source",
            backend,
            "synthetic-system",
            True,
            ("Gamma",),
            1,
            1,
            "synthetic common reduced coordinates",
            "synthetic-grid",
            10.0,
            12.0,
            "a" * 64,
            "synthetic-pseudopotential-alignment",
            BandEnergyUnit.HARTREE,
            "synthetic common zero",
            "synthetic-energy-alignment",
            f"{backend.value}:spectrum",
            ((eigenvalue,),),
        )

    def test__BandStructureComparator__execute_raises_on_overflow(self) -> None:
        """Evidence ID: SV-BAND-COMPARISON-007

        Subtracting opposite finite extremes must raise the documented range
        error rather than report a tolerance decision.
        """
        # Opposite signs make the exact difference twice the largest built-in float.
        limit = sys.float_info.max
        left = self.observation(DftBackend.QUANTUM_ESPRESSO, limit)
        right = self.observation(DftBackend.ABINIT, -limit)
        specification = BandComparisonSpecification(
            "synthetic-system",
            ("Gamma",),
            1,
            BandEnergyUnit.HARTREE,
            "synthetic-grid",
            "synthetic-pseudopotential-alignment",
            "synthetic-energy-alignment",
            0.0,
            0.0,
            0.0,
        )

        with pytest.raises(
            ValueError, match="^maximum_absolute_difference_hartree must be finite$"
        ):
            SUT().execute(left, right, specification)
