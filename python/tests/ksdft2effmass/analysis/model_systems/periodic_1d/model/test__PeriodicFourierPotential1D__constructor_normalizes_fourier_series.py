"""Software verification of PeriodicFourierPotential1D.

Evidence profile: routine

Scope: constructor normalizes fourier series.
"""

import numpy as np
import pytest

from ksdft2effmass.analysis.model_systems import PeriodicFourierPotential1D
from ksdft2effmass.operators import (
    PhysicalUnit,
    ScalarQuantity,
    VectorQuantity,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = PeriodicFourierPotential1D


class TestPeriodicFourierPotential1D:
    """Own this PeriodicFourierPotential1D requirement."""

    def test__PeriodicFourierPotential1D__constructor_normalizes_fourier_series(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-PERIODIC-ONE-D-003

        Requirement: Compatible harmonic units are canonicalized to the constant-term
        energy unit before evaluating the declared real Fourier series.

        Oracle: Direct analytic values for one cosine and one sine harmonic at three
        authored coordinates.

        Acceptance: Canonical coefficients and evaluated energies agree within the
        stated binary64 absolute tolerance.
        """
        potential = PeriodicFourierPotential1D(
            period=ScalarQuantity(2.0, PhysicalUnit("nanometer")),
            constant_coefficient=ScalarQuantity(1.0, PhysicalUnit("electron_volt")),
            cosine_coefficients=VectorQuantity(
                np.asarray([500.0], dtype=np.float64),
                PhysicalUnit("millielectron_volt"),
            ),
            sine_coefficients=VectorQuantity(
                np.asarray([250.0], dtype=np.float64),
                PhysicalUnit("millielectron_volt"),
            ),
        )

        assert potential.harmonic_count == 1
        np.testing.assert_allclose(potential.cosine_coefficients.magnitude, [0.5])
        np.testing.assert_allclose(potential.sine_coefficients.magnitude, [0.25])
        values = potential.evaluate(
            VectorQuantity(
                np.asarray([0.0, 0.5, 1.0], dtype=np.float64),
                PhysicalUnit("nanometer"),
            )
        )
        np.testing.assert_allclose(values.magnitude, [1.5, 1.25, 0.5], atol=1.0e-15)
        assert values.unit == potential.constant_coefficient.unit
