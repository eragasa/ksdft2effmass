"""Verify the binary64 range of Periodic2DLatticeGeometry.bloch_wavevector.

Synthetic reduced coordinates exercise PhysKit quantity construction, not
physical model accuracy.
"""

from __future__ import annotations

import math
import sys

import numpy as np
import pytest
from projectkoios.physkit.units import PhysicalUnit, VectorQuantity

from ksdft2effmass.periodic2d.geometry import Periodic2DLatticeGeometry

pytestmark: list[pytest.MarkDecorator] = [
    pytest.mark.integration,
    pytest.mark.software_verification,
]


@pytest.mark.parametrize(
    argnames="direction",
    argvalues=(
        pytest.param((1.0, 0.0), id="positive-first-axis"),
        pytest.param((-1.0, 0.0), id="negative-first-axis"),
        pytest.param((0.0, 1.0), id="positive-second-axis"),
        pytest.param((0.0, -1.0), id="negative-second-axis"),
    ),
)
class TestPeriodic2DLatticeGeometry:
    """Check that each axis yields a finite physical vector or rejects overflow."""

    def _square_geometry(self) -> Periodic2DLatticeGeometry:
        """Construct a fresh cell for each wavevector range check.

        Returns
        -------
        Periodic2DLatticeGeometry
            Four-bohr primitive vectors aligned with the Cartesian axes.
        """
        return Periodic2DLatticeGeometry(
            primitive_basis_rows=((4.0, 0.0), (0.0, 4.0)),
            lattice_unit=PhysicalUnit(expression="bohr"),
        )

    def test__bloch_wavevector__finite_input__rejects_component_overflow(
        self, *, direction: tuple[float, float]
    ) -> None:
        """Require ValueError when one component overflows at the quantity boundary.

        The square cell scales each coordinate by π/2 in inverse bohr, so
        either finite binary64 limit exceeds the range of a physical component.

        Parameters
        ----------
        direction : tuple[float, float]
            Signed unit direction in reduced coordinates.
        """
        geometry: Periodic2DLatticeGeometry = self._square_geometry()
        limit: float = sys.float_info.max
        q: tuple[float, float] = (direction[0] * limit, direction[1] * limit)
        # Let NumPy deliver the overflowing product to PhysKit even on backends
        # that signal overflow during matrix multiplication.
        with (
            np.errstate(over="ignore"),
            pytest.raises(ValueError, match="magnitude.*finite"),
        ):
            geometry.bloch_wavevector(reduced_coordinates=q)

    def test__bloch_wavevector__large_finite_result__preserves_axis_and_scale(
        self, *, direction: tuple[float, float]
    ) -> None:
        """Keep the physical unit and direction at half the binary64 limit.

        The nonzero component divided by the limit is ±π/4. Allow four
        binary64 epsilons of relative error and require the other axis to be zero.

        Parameters
        ----------
        direction : tuple[float, float]
            Signed unit direction in reduced coordinates.
        """
        geometry: Periodic2DLatticeGeometry = self._square_geometry()
        half: float = sys.float_info.max / 2
        k: VectorQuantity = geometry.bloch_wavevector(
            reduced_coordinates=(direction[0] * half, direction[1] * half)
        )
        assert k.unit == geometry.reciprocal_lattice_unit
        # Form π/4 first to avoid overflow. Dividing the result by the limit
        # could round a small nonzero component on the inactive axis to zero.
        expected: float = (math.pi / 4) * sys.float_info.max
        np.testing.assert_allclose(
            actual=k.magnitude,
            desired=np.asarray(a=direction) * expected,
            rtol=4 * sys.float_info.epsilon,
            atol=0.0,
        )
