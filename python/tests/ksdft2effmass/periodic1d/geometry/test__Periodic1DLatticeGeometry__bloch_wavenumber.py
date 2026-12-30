"""Verify the binary64 range of Periodic1DLatticeGeometry.bloch_wavenumber.

Synthetic reduced coordinates exercise PhysKit quantity construction, not
physical model accuracy.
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


@pytest.mark.parametrize(
    argnames="sign",
    argvalues=(pytest.param(1.0, id="positive"), pytest.param(-1.0, id="negative")),
)
class TestPeriodic1DLatticeGeometry:
    """Check the physical wavenumber on both sides of the binary64 limit."""

    def test__bloch_wavenumber__finite_input__rejects_overflow(
        self, *, sign: float
    ) -> None:
        """Require ValueError rather than a nonfinite scalar quantity.

        For a four-bohr period the reciprocal period is π/2 inverse bohr.
        Multiplying either finite binary64 limit by π/2 overflows.

        Parameters
        ----------
        sign : float
            Direction of the dimensionless reduced coordinate.
        """
        geometry: Periodic1DLatticeGeometry = Periodic1DLatticeGeometry(
            lattice_period=4.0, lattice_unit=PhysicalUnit(expression="bohr")
        )
        with pytest.raises(ValueError, match="magnitude.*finite"):
            geometry.bloch_wavenumber(reduced_coordinate=sign * sys.float_info.max)

    def test__bloch_wavenumber__large_finite_result__preserves_scale(
        self, *, sign: float
    ) -> None:
        """Keep the physical unit and sign at half the binary64 limit.

        The normalized magnitude is ±π/4. Allow four binary64 epsilons of
        relative error for the reciprocal period, multiplication and scaling.

        Parameters
        ----------
        sign : float
            Direction of the dimensionless reduced coordinate.
        """
        geometry: Periodic1DLatticeGeometry = Periodic1DLatticeGeometry(
            lattice_period=4.0, lattice_unit=PhysicalUnit(expression="bohr")
        )
        k: ScalarQuantity = geometry.bloch_wavenumber(
            reduced_coordinate=sign * (sys.float_info.max / 2)
        )
        assert k.unit == geometry.reciprocal_lattice_unit
        # Normalize before comparison so the oracle never forms 2π times q.
        assert k.magnitude / sys.float_info.max == pytest.approx(
            expected=sign * (math.pi / 4), rel=4 * sys.float_info.epsilon, abs=0.0
        )
