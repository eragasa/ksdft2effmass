"""Software verification of ObservedConvergenceOrderEstimator.

Evidence profile: routine

Scope: execute recovers second order.
"""

import numpy as np
import pytest

from ksdft2effmass.analysis import ObservedConvergenceOrderEstimator
from ksdft2effmass.operators import Unitless, VectorQuantity

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = ObservedConvergenceOrderEstimator


class TestObservedConvergenceOrderEstimator:
    """Own this ObservedConvergenceOrderEstimator requirement."""

    def test__ObservedConvergenceOrderEstimator__execute_recovers_second_order(
        self,
    ) -> None:
        """Evidence ID: SV-ANALYSIS-ORDER-001

        Requirement: Adjacent orders use logarithmic error and spacing ratios.

        Acceptance: Errors proportional to spacing squared produce two orders equal
        to two and the retained leading-None sequence.
        """
        result = ObservedConvergenceOrderEstimator().execute(
            VectorQuantity(np.array([0.5, 0.25, 0.125]), Unitless()),
            VectorQuantity(np.array([0.25, 0.0625, 0.015625]), Unitless()),
        )

        assert result.nullable_orders() == (None, 2.0, 2.0)
