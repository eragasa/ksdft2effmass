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

    def test__PlaneWaveBlochHamiltonian2DConstructor__execute_matches_kinetic_energies(
        self,
    ) -> None:
        r"""The diagonal equals ``3*(0.25**2 + (2*(-0.2))**2) + 1.2`` eV."""
        request = PlaneWaveBlochHamiltonian2DRequest(
            self.rectangular_model(), (0.25, -0.2), 1.0e-14
        )

        result = PlaneWaveBlochHamiltonian2DConstructor().execute(request)

        expected = 3.0 * (0.25**2 + (-0.4) ** 2) + 1.2
        assert result.represented_matrix.unit == PhysicalUnit("electron_volt")
        assert result.represented_matrix.magnitude.shape == (1, 1)
        assert np.isclose(
            result.represented_matrix.magnitude[0, 0],
            expected,
            rtol=0.0,
            atol=4.0e-16,
        )
        assert result.maximum_duality_residual <= 1.0e-14
        assert not result.represented_matrix.magnitude.flags.writeable
