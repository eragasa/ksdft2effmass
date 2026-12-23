"""Software verification for ``PlaneWaveBlochHamiltonian2DResult``."""

import numpy as np
import pytest
from projectkoios.physkit.periodic.lattice import (
    DirectLattice2D,
    ReciprocalLattice2D,
)

from ksdft2effmass.analysis.model_systems import (
    PlaneWaveBlochHamiltonian2DModel,
    PlaneWaveBlochHamiltonian2DRequest,
    PlaneWaveBlochHamiltonian2DResult,
)
from ksdft2effmass.operators import ComplexMatrixQuantity, ScalarQuantity, Unitless

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]


class TestPlaneWaveBlochHamiltonian2DResult:
    """Verify this PlaneWaveBlochHamiltonian2DResult requirement."""

    @staticmethod
    def request() -> PlaneWaveBlochHamiltonian2DRequest:
        """Return one zero-potential one-state request for result tests."""
        direct = DirectLattice2D(
            np.array((2.0 * np.pi, 0.0)),
            np.array((0.0, 2.0 * np.pi)),
        )
        reciprocal = ReciprocalLattice2D.from_direct_lattice(direct)
        model = PlaneWaveBlochHamiltonian2DModel(
            direct,
            reciprocal,
            0,
            (),
            ScalarQuantity(1.0, Unitless()),
            "state",
            "basis",
            "zero",
        )
        return PlaneWaveBlochHamiltonian2DRequest(model, (0.0, 0.0), 1.0e-14)

    def test__PlaneWaveBlochHamiltonian2DResult__constructor_checks_residual(
        self,
    ) -> None:
        """A result cannot retain a duality residual rejected by its request."""
        with pytest.raises(ValueError, match="exceeds"):
            PlaneWaveBlochHamiltonian2DResult(
                self.request(),
                2.0e-14,
                ComplexMatrixQuantity(
                    np.eye(1, dtype=np.complex128),
                    Unitless(),
                ),
            )
