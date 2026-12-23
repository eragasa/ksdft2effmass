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
    PlaneWaveFourierCoefficient2D,
)
from ksdft2effmass.operators import PhysicalUnit, ScalarQuantity

pytestmark = [pytest.mark.unit, pytest.mark.numerical_verification]


class TestPlaneWaveBlochHamiltonian2DConstructor:
    """Verify this PlaneWaveBlochHamiltonian2DConstructor requirement."""

    @staticmethod
    def rectangular_model() -> PlaneWaveBlochHamiltonian2DModel:
        """Return a rectangular model with analytically known reciprocal scaling."""
        direct = DirectLattice2D(
            np.array((2.0 * np.pi, 0.0)),
            np.array((0.0, np.pi)),
        )
        reciprocal = ReciprocalLattice2D.from_direct_lattice(direct)
        return PlaneWaveBlochHamiltonian2DModel(
            direct,
            reciprocal,
            0,
            (PlaneWaveFourierCoefficient2D((0, 0), 1.2 + 0.0j),),
            ScalarQuantity(3.0, PhysicalUnit("electron_volt")),
            "rectangular-spinless-state",
            "single-reciprocal-mode",
            "constant-potential-zero",
        )

    def test__PlaneWaveBlochHamiltonian2DConstructor__execute_uses_row_minus_column(
        self,
    ) -> None:
        """Off-diagonal entries follow ``V[n_prime - n]`` and are Hermitian."""
        source = self.rectangular_model()
        model = PlaneWaveBlochHamiltonian2DModel(
            source.direct_lattice,
            source.reciprocal_lattice,
            1,
            (
                PlaneWaveFourierCoefficient2D((-1, 0), 0.5 + 0.25j),
                PlaneWaveFourierCoefficient2D((1, 0), 0.5 - 0.25j),
            ),
            source.kinetic_scale,
            source.state_space_identifier,
            source.basis_identifier,
            source.energy_reference,
        )

        result = PlaneWaveBlochHamiltonian2DConstructor().execute(
            PlaneWaveBlochHamiltonian2DRequest(model, (0.0, 0.0), 1.0e-14)
        )

        matrix = result.represented_matrix.magnitude
        assert matrix[4, 1] == 0.5 - 0.25j
        assert matrix[1, 4] == 0.5 + 0.25j
        assert np.array_equal(matrix, matrix.conj().T)
