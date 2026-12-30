"""Verify the binary64 range contract of Periodic2DLatticeGeometry.

These synthetic PhysKit inputs exercise software overflow handling, not the
physical accuracy of a lattice model.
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


class TestPeriodic2DLatticeGeometry:
    """Check that physical-to-reduced conversion validates the whole vector."""

    def _geometry(self) -> Periodic2DLatticeGeometry:
        """Construct the same square lattice for each independent range check.

        Returns
        -------
        Periodic2DLatticeGeometry
            Eight-bohr primitive vectors aligned with the Cartesian axes.
        """
        return Periodic2DLatticeGeometry(
            primitive_basis_rows=((8.0, 0.0), (0.0, 8.0)),
            lattice_unit=PhysicalUnit(expression="bohr"),
        )

    @pytest.mark.parametrize(
        argnames="components",
        argvalues=(
            pytest.param((sys.float_info.max, 0.0), id="positive-first-axis"),
            pytest.param((-sys.float_info.max, 0.0), id="negative-first-axis"),
            pytest.param((0.0, sys.float_info.max), id="positive-second-axis"),
            pytest.param((0.0, -sys.float_info.max), id="negative-second-axis"),
        ),
    )
    def test__reduced_coordinates__finite_input__rejects_component_overflow(
        self, *, components: tuple[float, float]
    ) -> None:
        """Reject the entire result if either component cannot fit in binary64.

        Each reduced component is 4/π times its Cartesian value in atomic
        units. A finite extremal component must therefore raise FloatingPointError.

        Parameters
        ----------
        components : tuple[float, float]
            Physical wavevector in inverse bohr with one extremal component.
        """
        k: VectorQuantity = VectorQuantity(
            magnitude=np.array(object=components),
            unit=PhysicalUnit(expression="1 / bohr"),
        )
        with pytest.raises(FloatingPointError, match="reduced coordinates"):
            self._geometry().reduced_coordinates(bloch_wavevector=k)

    def test__reduced_coordinates__skew_cell__uses_column_projections(self) -> None:
        """Check ordinary finite coordinates independently of the inverse map.

        For k = (π/2, -π/4) in inverse bohr the dot products with the two
        primitive vectors are π and -π/2. Divide by 2π and allow 1e-15
        absolute error for the binary64 solve on this well-scaled cell.
        """
        geometry: Periodic2DLatticeGeometry = Periodic2DLatticeGeometry(
            primitive_basis_rows=((2.0, 0.5), (0.0, 3.0)),
            lattice_unit=PhysicalUnit(expression="bohr"),
        )
        k: VectorQuantity = VectorQuantity(
            magnitude=np.array(object=[math.pi / 2, -math.pi / 4]),
            unit=PhysicalUnit(expression="1 / bohr"),
        )
        q: tuple[float, float] = geometry.reduced_coordinates(bloch_wavevector=k)
        assert q == pytest.approx(expected=(0.5, -0.25), rel=0.0, abs=1.0e-15)

    def test__reduced_coordinates__large_finite_result__preserves_both_axes(
        self,
    ) -> None:
        """Accept opposite signed half-maximum inputs on the square lattice.

        Compare q/max with ±2/π to avoid overflowing the oracle's intermediate
        products. Allow four binary64 epsilons for the solve and scaling.
        """
        half: float = sys.float_info.max / 2
        k: VectorQuantity = VectorQuantity(
            magnitude=np.array(object=[half, -half]),
            unit=PhysicalUnit(expression="1 / bohr"),
        )
        q: tuple[float, float] = self._geometry().reduced_coordinates(
            bloch_wavevector=k
        )
        assert (q[0] / sys.float_info.max, q[1] / sys.float_info.max) == pytest.approx(
            expected=(2 / math.pi, -2 / math.pi),
            rel=4 * sys.float_info.epsilon,
            abs=0.0,
        )
