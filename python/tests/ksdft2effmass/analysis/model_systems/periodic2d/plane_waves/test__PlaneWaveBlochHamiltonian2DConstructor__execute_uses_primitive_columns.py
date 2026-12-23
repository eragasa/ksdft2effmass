"""Numerical verification for ``PlaneWaveBlochHamiltonian2DConstructor``."""

import numpy as np
import pytest
from projectkoios.physkit.periodic.lattice import (
    DirectLattice2D,
    ReciprocalLattice2D,
)

from ksdft2effmass.analysis.model_systems import (
    PlaneWaveBlochHamiltonian2DConstructor,
    PlaneWaveBlochHamiltonian2DModel,
    PlaneWaveBlochHamiltonian2DRequest,
)
from ksdft2effmass.operators import PhysicalUnit, ScalarQuantity

pytestmark = [pytest.mark.unit, pytest.mark.numerical_verification]


class TestPlaneWaveBlochHamiltonian2DConstructor:
    """Verify this PlaneWaveBlochHamiltonian2DConstructor requirement."""

    def test__PlaneWaveBlochHamiltonian2DConstructor__execute_uses_primitive_columns(
        self,
    ) -> None:
        """A skew cell maps reduced momentum by ``B @ kappa``, not its transpose."""
        direct = DirectLattice2D(
            np.array((2.0 * np.pi, 0.0)),
            np.array((np.pi, 2.0 * np.pi)),
        )
        model = PlaneWaveBlochHamiltonian2DModel(
            direct,
            ReciprocalLattice2D.from_direct_lattice(direct),
            0,
            (),
            ScalarQuantity(2.0, PhysicalUnit("electron_volt")),
            "skew-spinless-state",
            "single-reciprocal-mode",
            "kinetic-zero",
        )

        result = PlaneWaveBlochHamiltonian2DConstructor().execute(
            PlaneWaveBlochHamiltonian2DRequest(model, (0.2, -0.1), 1.0e-14)
        )

        # A = [[2*pi, pi], [0, 2*pi]] gives B = [[1, 0], [-1/2, 1]].
        # Therefore B @ (0.2, -0.1) = (0.2, -0.2) and 2*|B*kappa|^2 = 0.16.
        assert np.isclose(
            result.represented_matrix.magnitude[0, 0],
            0.16,
            rtol=0.0,
            atol=2.0e-16,
        )
