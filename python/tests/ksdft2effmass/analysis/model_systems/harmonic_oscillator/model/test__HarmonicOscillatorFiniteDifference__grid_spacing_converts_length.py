"""Software verification of HarmonicOscillatorFiniteDifference.

Evidence profile: routine

Scope: grid spacing converts length.
"""

import numpy as np
import pytest

from ksdft2effmass.analysis.model_systems import (
    DirichletBoundaryCondition,
    DirichletInterval,
    UniformCartesianGrid1D,
)
from ksdft2effmass.analysis.model_systems.harmonic_oscillator import (
    HarmonicOscillatorAnalytical,
    HarmonicOscillatorFiniteDifference,
    HarmonicOscillatorParameters,
    PhysicalUnit,
    ScalarQuantity,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = HarmonicOscillatorFiniteDifference


class TestHarmonicOscillatorFiniteDifference:
    """Own this HarmonicOscillatorFiniteDifference requirement."""

    def test__HarmonicOscillatorFiniteDifference__grid_spacing_converts_length(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-HO-016

        Requirement: The physical model accepts compatible interval length units and
        canonicalizes represented coordinates and Hamiltonians to meters and joules.

        Acceptance: A one-meter half-width represented as 100 centimeters and a
        0.5-meter spacing produce canonical meter grid values and a joule matrix.
        """
        analytical = HarmonicOscillatorAnalytical(
            HarmonicOscillatorParameters(
                hbar=ScalarQuantity(1.0, PhysicalUnit("joule * second")),
                mass=ScalarQuantity(1.0, PhysicalUnit("kilogram")),
                omega=ScalarQuantity(1.0, PhysicalUnit("1 / second")),
            )
        )
        model = HarmonicOscillatorFiniteDifference(
            analytical,
            DirichletInterval(
                UniformCartesianGrid1D(
                    ScalarQuantity(-100.0, PhysicalUnit("centimeter")),
                    ScalarQuantity(100.0, PhysicalUnit("centimeter")),
                    ScalarQuantity(50.0, PhysicalUnit("centimeter")),
                ),
                DirichletBoundaryCondition(
                    ScalarQuantity(0.0, PhysicalUnit("meter ** -0.5"))
                ),
            ),
        )

        assert model.grid_spacing == ScalarQuantity(0.5, PhysicalUnit("meter"))
        np.testing.assert_array_equal(
            model.grid_coordinates().magnitude, [-0.5, 0.0, 0.5]
        )
        assert model.hamiltonian().unit == PhysicalUnit("joule")
