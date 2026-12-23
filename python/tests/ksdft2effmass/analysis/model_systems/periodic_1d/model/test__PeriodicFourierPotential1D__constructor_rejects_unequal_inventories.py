"""Software verification of PeriodicFourierPotential1D.

Evidence profile: routine

Scope: constructor rejects unequal inventories.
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

    def test__PeriodicFourierPotential1D__constructor_rejects_unequal_inventories(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-PERIODIC-ONE-D-005

        Requirement: Every retained harmonic has paired cosine and sine coefficients,
        including an explicit zero where one channel is absent.

        Acceptance: Unequal inventory lengths raise ``ValueError`` rather than
        silently padding missing coefficients.
        """
        with pytest.raises(ValueError, match="equal length"):
            PeriodicFourierPotential1D(
                period=ScalarQuantity(1.0, Unitless()),
                constant_coefficient=ScalarQuantity(0.0, Unitless()),
                cosine_coefficients=VectorQuantity(np.asarray([1.0]), Unitless()),
                sine_coefficients=VectorQuantity(np.asarray([]), Unitless()),
            )
