"""Verify the binary64 range contract of Periodic3DLatticeGeometry.

These synthetic PhysKit wavevectors test software overflow handling and
coordinate order, not the physical accuracy of a lattice model.
"""

from __future__ import annotations

import math
import sys

import numpy as np
import pytest
from projectkoios.physkit.units import PhysicalUnit, VectorQuantity

from ksdft2effmass.periodic3d.geometry import Periodic3DLatticeGeometry

pytestmark: list[pytest.MarkDecorator] = [
    pytest.mark.integration,
    pytest.mark.software_verification,
]


class TestPeriodic3DLatticeGeometry:
    """Check physical-to-reduced conversion on cubic and skew cells."""

    def _cubic_geometry(self) -> Periodic3DLatticeGeometry:
        """Build a fresh cell for each binary64 range check.

        Returns
        -------
        Periodic3DLatticeGeometry
            Eight-bohr primitive vectors aligned with the Cartesian axes.
        """
        return Periodic3DLatticeGeometry(
            primitive_basis_rows=(
                (8.0, 0.0, 0.0),
                (0.0, 8.0, 0.0),
                (0.0, 0.0, 8.0),
            ),
            lattice_unit=PhysicalUnit(expression="bohr"),
        )

    @pytest.mark.parametrize(
        argnames="components",
        argvalues=(
            pytest.param((sys.float_info.max, 0.0, 0.0), id="positive-first-axis"),
            pytest.param((-sys.float_info.max, 0.0, 0.0), id="negative-first-axis"),
            pytest.param((0.0, sys.float_info.max, 0.0), id="positive-second-axis"),
            pytest.param((0.0, -sys.float_info.max, 0.0), id="negative-second-axis"),
            pytest.param((0.0, 0.0, sys.float_info.max), id="positive-third-axis"),
            pytest.param((0.0, 0.0, -sys.float_info.max), id="negative-third-axis"),
        ),
    )
    def test__reduced_coordinates__finite_input__rejects_component_overflow(
        self, *, components: tuple[float, float, float]
    ) -> None:
        """Reject the whole vector when one reduced component cannot fit.

        Each component scales by 4/π in atomic units on this cell. At either
        binary64 limit the conversion must raise FloatingPointError, regardless
        of which other components the solve contaminates.

        Parameters
        ----------
        components : tuple[float, float, float]
            Cartesian wavevector in inverse bohr with one extremal component.
        """
        geometry: Periodic3DLatticeGeometry = self._cubic_geometry()
        k: VectorQuantity = VectorQuantity(
            magnitude=np.array(object=components),
            unit=PhysicalUnit(expression="1 / bohr"),
        )
        with pytest.raises(FloatingPointError, match="reduced coordinates"):
            geometry.reduced_coordinates(bloch_wavevector=k)

    @pytest.mark.parametrize(
        argnames="sign",
        argvalues=(pytest.param(1.0, id="forward"), pytest.param(-1.0, id="reversed")),
    )
    def test__reduced_coordinates__large_finite_result__preserves_all_axes(
        self, *, sign: float
    ) -> None:
        """Keep signed half-maximum inputs when all three results fit.

        Compare q/max with signed multiples of 2/π. Allow four binary64
        epsilons of relative error for the reciprocal basis, solve and scaling.

        Parameters
        ----------
        sign : float
            Orientation of the mixed-sign Cartesian wavevector.
        """
        half: float = sign * (sys.float_info.max / 2)
        k: VectorQuantity = VectorQuantity(
            magnitude=np.array(object=[half, -half, half]),
            unit=PhysicalUnit(expression="1 / bohr"),
        )
        q: tuple[float, float, float] = self._cubic_geometry().reduced_coordinates(
            bloch_wavevector=k
        )
        # Normalize first: computing 8*k before division by 2π would overflow.
        scaled: tuple[float, ...] = tuple(value / sys.float_info.max for value in q)
        expected: float = sign * (2 / math.pi)
        assert scaled == pytest.approx(
            expected=(expected, -expected, expected),
            rel=4 * sys.float_info.epsilon,
            abs=0.0,
        )

    def test__reduced_coordinates__skew_cell__uses_column_projections(self) -> None:
        """Verify ordinary coordinates independently of the inverse map.

        For k = (π/2, -π/4, π/8) in inverse bohr, its dot products with the
        primitive vectors are π, -π/2 and 3π/4. Divide by 2π and allow 1e-15
        absolute error for the binary64 solve on this well-scaled cell.
        """
        geometry: Periodic3DLatticeGeometry = Periodic3DLatticeGeometry(
            primitive_basis_rows=(
                (2.0, 0.5, 0.25),
                (0.0, 3.0, -0.5),
                (0.0, 0.0, 4.0),
            ),
            lattice_unit=PhysicalUnit(expression="bohr"),
        )
        k: VectorQuantity = VectorQuantity(
            magnitude=np.array(object=[math.pi / 2, -math.pi / 4, math.pi / 8]),
            unit=PhysicalUnit(expression="1 / bohr"),
        )
        q: tuple[float, float, float] = geometry.reduced_coordinates(bloch_wavevector=k)
        assert q == pytest.approx(expected=(0.5, -0.25, 0.375), rel=0.0, abs=1.0e-15)
