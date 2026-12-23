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

    @pytest.mark.parametrize(
        ("period", "kinetic_scale"),
        (
            (1.0e-200, 1.0),
            (1.0e150, float(np.nextafter(0.0, 1.0))),
            (5.0, 1.0e308),
        ),
    )
    def test__FiniteDifferenceBlochHamiltonian2DModel__constructor_checks_stencil_range(
        self,
        period: float,
        kinetic_scale: float,
    ) -> None:
        """Overflow, underflow, and nonrepresentable diagonals fail explicitly."""
        unit = Unitless()
        basis = UniformPeriodicCoordinateBasis2D(period, 5, "test.basis")

        with pytest.raises(
            OverflowError,
            match="binary64|finite-difference kinetic",
        ):
            FiniteDifferenceBlochHamiltonian2DModel(
                basis=basis,
                potential_samples=MatrixQuantity(np.zeros((5, 5)), unit),
                kinetic_scale=ScalarQuantity(kinetic_scale, unit),
                source_identifier="test.source",
                operator_identifier="test.operator",
                state_space_identifier="test.state-space",
                energy_reference="test.zero",
                provenance_identifier="test.provenance",
            )
