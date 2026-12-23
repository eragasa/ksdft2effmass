"""Software verification of finite-difference model construction.

Synthetic arrays exercise metadata, shape, unit, and binary64 representability
invariants. They do not establish discretization convergence, continuum accuracy,
physical adequacy, scientific validation, uncertainty quantification, or acceptance.
"""

from typing import TypedDict

import numpy as np
import pytest

from ksdft2effmass.analysis.model_systems import (
    FiniteDifferenceBlochHamiltonian2DModel,
    UniformPeriodicCoordinateBasis2D,
)
from ksdft2effmass.operators import (
    MatrixQuantity,
    PhysicalUnit,
    ScalarQuantity,
    Unitless,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]


class ModelConstructionInputs(TypedDict):
    """Exact shared keywords for the two invalid-potential cases."""

    basis: UniformPeriodicCoordinateBasis2D
    kinetic_scale: ScalarQuantity
    source_identifier: str
    operator_identifier: str
    state_space_identifier: str
    energy_reference: str
    provenance_identifier: str


class TestFiniteDifferenceBlochHamiltonian2DModel:
    """Verify this FiniteDifferenceBlochHamiltonian2DModel requirement."""

    def test__FiniteDifferenceBlochHamiltonian2DModel__constructor_checks_potential(
        self,
    ) -> None:
        """Grid shape and energy unit cannot be supplied by dimensional inference."""
        basis = UniformPeriodicCoordinateBasis2D(2.0 * np.pi, 5, "test.basis")
        unit = Unitless()
        arguments = ModelConstructionInputs(
            basis=basis,
            kinetic_scale=ScalarQuantity(1.0, unit),
            source_identifier="test.source",
            operator_identifier="test.operator",
            state_space_identifier="test.state-space",
            energy_reference="test.zero",
            provenance_identifier="test.provenance",
        )

        with pytest.raises(ValueError, match="shape"):
            FiniteDifferenceBlochHamiltonian2DModel(
                potential_samples=MatrixQuantity(np.zeros((4, 4)), unit),
                **arguments,
            )
        with pytest.raises(ValueError, match="one unit"):
            FiniteDifferenceBlochHamiltonian2DModel(
                potential_samples=MatrixQuantity(
                    np.zeros((5, 5)), PhysicalUnit("joule")
                ),
                **arguments,
            )
