"""Software verification of PeriodicFourierPotential1D.

Evidence profile: routine

Scope: constructor converts reciprocal period.
"""

import numpy as np
import pytest

from ksdft2effmass.analysis.model_systems import PeriodicFourierPotential1D
from ksdft2effmass.operators import (
    ScalarQuantity,
    Unitless,
    VectorQuantity,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = PeriodicFourierPotential1D


class TestPeriodicFourierPotential1D:
    """Own this PeriodicFourierPotential1D requirement."""

    def test__PeriodicFourierPotential1D__constructor_converts_reciprocal_period(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-PERIODIC-ONE-D-004

        Requirement: A dimensionless period ``2*pi`` maps to reciprocal period one in
        the explicitly requested dimensionless reciprocal convention.

        Oracle: The analytic identity ``2*pi / (2*pi) = 1``.

        Acceptance: The returned built-in float equals one exactly for this input.
        """
        potential = PeriodicFourierPotential1D(
            period=ScalarQuantity(2.0 * np.pi, Unitless()),
            constant_coefficient=ScalarQuantity(0.0, Unitless()),
            cosine_coefficients=VectorQuantity(np.asarray([]), Unitless()),
            sine_coefficients=VectorQuantity(np.asarray([]), Unitless()),
        )

        assert potential.reciprocal_period_in(ScalarQuantity(1.0, Unitless())) == 1.0
