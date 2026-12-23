"""Software verification of finite-difference model construction.

Synthetic arrays exercise metadata, shape, unit, and binary64 representability
invariants. They do not establish discretization convergence, continuum accuracy,
physical adequacy, scientific validation, uncertainty quantification, or acceptance.
"""

import numpy as np
import pytest

from ksdft2effmass.analysis.model_systems import (
    FiniteDifferenceBlochHamiltonian2DModel,
    UniformPeriodicCoordinateBasis2D,
)
from ksdft2effmass.operators import (
    MatrixQuantity,
    ScalarQuantity,
    Unitless,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]


class TestFiniteDifferenceBlochHamiltonian2DModel:
    """Verify this FiniteDifferenceBlochHamiltonian2DModel requirement."""

    def test__FiniteDifferenceBlochHamiltonian2DModel__constructor_rejects_sum_overflow(
        self,
    ) -> None:
        """Finite inputs cannot compose a nonfinite represented diagonal."""
        unit = Unitless()

        with pytest.raises(OverflowError, match="represented diagonal"):
            FiniteDifferenceBlochHamiltonian2DModel(
                basis=UniformPeriodicCoordinateBasis2D(5.0, 5, "test.basis"),
                potential_samples=MatrixQuantity(np.full((5, 5), 5.0e307), unit),
                kinetic_scale=ScalarQuantity(4.0e307, unit),
                source_identifier="test.source",
                operator_identifier="test.operator",
                state_space_identifier="test.state-space",
                energy_reference="test.zero",
                provenance_identifier="test.provenance",
            )
