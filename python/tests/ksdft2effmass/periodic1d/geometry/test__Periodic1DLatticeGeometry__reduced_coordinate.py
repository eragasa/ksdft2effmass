"""Verify the binary64 range contract of Periodic1DLatticeGeometry.

These synthetic PhysKit inputs exercise software overflow handling, not the
physical accuracy of a lattice model.
"""

from __future__ import annotations

import math
import sys

import pytest
from projectkoios.physkit.units import PhysicalUnit, ScalarQuantity

from ksdft2effmass.periodic1d.geometry import Periodic1DLatticeGeometry

pytestmark: list[pytest.MarkDecorator] = [
    pytest.mark.integration,
    pytest.mark.software_verification,
]


class TestPeriodic1DLatticeGeometry:
    """Check physical-to-reduced conversion on both sides of the float limit."""

    @pytest.mark.parametrize(
        argnames="wavenumber",
        argvalues=(
            pytest.param(sys.float_info.max, id="positive-limit"),
            pytest.param(-sys.float_info.max, id="negative-limit"),
        ),
    )
    def test__reduced_coordinate__finite_input__rejects_overflow(
        self, *, wavenumber: float
    ) -> None:
        """Reject an unrepresentable q even though the physical k is finite.

        At eight bohr, q = 4k/π in atomic units. Either binary64 limit
        therefore requires a FloatingPointError rather than an infinite q.

        Parameters
        ----------
        wavenumber : float
            Extremal finite wavenumber in inverse bohr.
        """
        geometry: Periodic1DLatticeGeometry = Periodic1DLatticeGeometry(
            lattice_period=8.0, lattice_unit=PhysicalUnit(expression="bohr")
        )
        k: ScalarQuantity = ScalarQuantity(
            magnitude=wavenumber, unit=PhysicalUnit(expression="1 / bohr")
        )
        with pytest.raises(FloatingPointError, match="reduced coordinate"):
            geometry.reduced_coordinate(bloch_wavenumber=k)

    @pytest.mark.parametrize(
        argnames="sign",
        argvalues=(pytest.param(1.0, id="positive"), pytest.param(-1.0, id="negative")),
    )
    def test__reduced_coordinate__large_finite_result__preserves_scale(
        self, *, sign: float
    ) -> None:
        """Accept half the maximum k when the reduced coordinate still fits.

        Compare q/max with ±2/π to avoid overflowing the oracle's intermediate
        product. Allow four binary64 epsilons for the reciprocal and scaling.

        Parameters
        ----------
        sign : float
            Direction of the physical wavenumber.
        """
        geometry: Periodic1DLatticeGeometry = Periodic1DLatticeGeometry(
            lattice_period=8.0, lattice_unit=PhysicalUnit(expression="bohr")
        )
        k: ScalarQuantity = ScalarQuantity(
            magnitude=sign * (sys.float_info.max / 2),
            unit=PhysicalUnit(expression="1 / bohr"),
        )
        q: float = geometry.reduced_coordinate(bloch_wavenumber=k)
        assert q / sys.float_info.max == pytest.approx(
            expected=sign * (2 / math.pi), rel=4 * sys.float_info.epsilon, abs=0.0
        )
