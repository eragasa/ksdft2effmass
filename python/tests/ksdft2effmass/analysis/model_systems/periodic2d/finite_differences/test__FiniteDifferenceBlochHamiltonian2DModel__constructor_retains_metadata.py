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
from ksdft2effmass.operators import MatrixQuantity, ScalarQuantity, Unitless

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]


class TestFiniteDifferenceBlochHamiltonian2DModel:
    """Verify this FiniteDifferenceBlochHamiltonian2DModel requirement."""

    @staticmethod
    def model() -> FiniteDifferenceBlochHamiltonian2DModel:
        """Return one synthetic dimensionless five-by-five representation model."""
        unit = Unitless()
        return FiniteDifferenceBlochHamiltonian2DModel(
            basis=UniformPeriodicCoordinateBasis2D(
                2.0 * np.pi,
                5,
                "test.uniform.x_outer_y_inner.euclidean",
            ),
            potential_samples=MatrixQuantity(np.zeros((5, 5)), unit),
            kinetic_scale=ScalarQuantity(1.0, unit),
            source_identifier="test.source",
            operator_identifier="test.operator",
            state_space_identifier="test.state-space",
            energy_reference="test.zero",
            provenance_identifier="test.centered-second-order.v1",
        )

    def test__FiniteDifferenceBlochHamiltonian2DModel__constructor_retains_metadata(
        self,
    ) -> None:
        """The model fixes grid, normalization, units, identities, and provenance."""
        model = self.model()

        assert model.represented_dimension == 25
        assert model.basis.ordering == "x_outer_y_inner"
        assert model.basis.normalization == "euclidean_site_basis"
        assert model.spin_convention == "spinless_scalar"
        assert model.stencil == "centered_second_order"
        assert model.kinetic_stencil_coefficient > 0.0
        assert model.potential_samples.unit == model.kinetic_scale.unit
        assert not model.potential_samples.magnitude.flags.writeable
