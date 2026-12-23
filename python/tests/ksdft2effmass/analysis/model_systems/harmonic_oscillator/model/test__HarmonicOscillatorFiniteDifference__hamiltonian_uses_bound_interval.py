"""Software verification of HarmonicOscillatorFiniteDifference.

Evidence profile: routine

Scope: hamiltonian uses bound interval.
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
    HarmonicOscillatorNondimensionalizer,
    ScalarQuantity,
    Unitless,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = HarmonicOscillatorFiniteDifference


class TestHarmonicOscillatorFiniteDifference:
    """Own this HarmonicOscillatorFiniteDifference requirement."""

    @staticmethod
    def analytical() -> HarmonicOscillatorAnalytical:
        """Return the shared dimensionless analytical model."""
        return HarmonicOscillatorAnalytical(
            HarmonicOscillatorNondimensionalizer().execute(
                hbar=1.0, mass=1.0, omega=1.0
            )
        )

    def test__HarmonicOscillatorFiniteDifference__hamiltonian_uses_bound_interval(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-HO-012

        Requirement: The finite-difference oscillator composes one reusable interval
        with harmonic potential and kinetic-energy operators.

        Acceptance: ``b=1`` and ``h=0.5`` produce three interior points and the exact
        declared dimensionless matrix; nonhomogeneous boundary data are rejected.
        """
        interval = DirichletInterval(
            UniformCartesianGrid1D(
                ScalarQuantity(-1.0, Unitless()),
                ScalarQuantity(1.0, Unitless()),
                ScalarQuantity(0.5, Unitless()),
            ),
            DirichletBoundaryCondition(ScalarQuantity(0.0, Unitless())),
        )
        model = HarmonicOscillatorFiniteDifference(self.analytical(), interval)

        assert model.interior_points == 3
        assert model.grid_spacing == ScalarQuantity(0.5, Unitless())
        np.testing.assert_array_equal(
            model.grid_coordinates().magnitude, [-0.5, 0.0, 0.5]
        )
        np.testing.assert_array_equal(
            model.hamiltonian().to_dense().magnitude,
            np.array([[4.125, -2.0, 0.0], [-2.0, 4.0, -2.0], [0.0, -2.0, 4.125]]),
        )
        assert isinstance(model.hamiltonian().unit, Unitless)
        assert not model.hamiltonian().data.flags.writeable
        with pytest.raises(ValueError, match="requires homogeneous"):
            HarmonicOscillatorFiniteDifference(
                self.analytical(),
                DirichletInterval(
                    interval.grid,
                    DirichletBoundaryCondition(ScalarQuantity(1.0, Unitless())),
                ),
            )
