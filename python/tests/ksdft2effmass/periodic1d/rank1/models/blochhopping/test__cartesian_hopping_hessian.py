"""Numerically verify the Cartesian hopping Hessian of a synthetic Bloch entry.

The KSD rank-one model and geometry, PhysKit evaluator, and analytic derivative
must agree for this finite support. No band or effective mass is validated.

For R = n a and q = a k / (2π), exp(i k R) = exp(2π i q n). The mixed
entry weight -R_α R_β in Formal CM-BLOCH-JET-THM-001 reduces here to
-R²: (a / (2π))² ∂²_q multiplies each phase by -(n a)².
"""

from __future__ import annotations

import math

import numpy as np
import pytest
from numpy.typing import NDArray
from projectkoios.physkit.solidstate.tb.bloch import (
    DenseBlockHoppingBlochEvaluation,
    DenseBlockHoppingBlochEvaluator,
)
from projectkoios.physkit.units import (
    MatrixQuantity,
    PhysicalUnit,
    ScalarQuantity,
    Unitless,
    UnitSystem,
)

from ksdft2effmass.periodic1d.geometry import Periodic1DLatticeGeometry
from ksdft2effmass.periodic1d.rank1.models.blochhopping import (
    Periodic1DRank1BlochHoppingModel,
)

pytestmark: list[pytest.MarkDecorator] = [
    pytest.mark.integration,
    pytest.mark.numerical_verification,
]


class TestCartesianHoppingHessian:
    """Compare the Cartesian derivative of sampled 1 × 1 blocks with an analytic oracle.

    Check the phase sign on full support and the signed Hessian change when
    the second-neighbor pair is omitted from the same cell basis.
    """

    # At h = 2^-10 the leading five-point error in hartree bohr² is at most
    # ((2πh)^4 + 2(4πh)^4)/90 < 6e-10. Reserve the rest for binary64 roundoff
    # amplified by (a/(2πh))². At π/8, dropping a or 2π in the chain rule
    # scales the order-one result by 1/4 or (2π)², far outside this allowance.
    atol: float = 1.0e-9

    def _entry_hessian(self, *, k: float, full: bool) -> complex:
        """Sample the same basis and energy zero on a centered reduced stencil.

        Parameters
        ----------
        k : float
            Cartesian wavenumber in inverse bohr.
        full : bool
            Include the second-neighbor pair in addition to n = 0, ±1.

        Returns
        -------
        complex
            Five-point estimate of the Cartesian entry derivative in hartree bohr².
        """
        geometry: Periodic1DLatticeGeometry = Periodic1DLatticeGeometry(
            lattice_period=2.0, lattice_unit=PhysicalUnit(expression="bohr")
        )
        model: Periodic1DRank1BlochHoppingModel = (
            Periodic1DRank1BlochHoppingModel.from_lattice_kinetic_parameters(
                identifier="synthetic-full" if full else "synthetic-retained",
                geometry=geometry,
                unit_system=UnitSystem.ATOMIC,
                energy_reference="synthetic-zero",
                basis_identifier="synthetic-cell-basis",
                normalized_onsite=1.0,
                normalized_positive_hoppings=(
                    ((1, 0.5), (2, 0.25j)) if full else ((1, 0.5),)
                ),
            )
        )
        q: float = geometry.reduced_coordinate(
            bloch_wavenumber=ScalarQuantity(
                magnitude=k, unit=PhysicalUnit(expression="1 / bohr")
            )
        )
        h: float = 2.0**-10
        points: NDArray[np.float64] = q + h * np.arange(-2.0, stop=3.0)[:, None]
        evaluation: DenseBlockHoppingBlochEvaluation = (
            DenseBlockHoppingBlochEvaluator().evaluate(
                model=model.block_hopping_model,
                fractional_wave_vectors=MatrixQuantity(
                    magnitude=points, unit=Unitless()
                ),
            )
        )
        entries: NDArray[np.complex128] = np.asarray(
            a=[block.magnitude[0, 0] for block in evaluation.bloch_matrices],
            dtype=np.complex128,
        )
        d2_q: complex = complex(
            np.dot(a=[-1, 16, -30, 16, -1], b=entries) / (12 * h**2)
        )
        return (geometry.lattice_period / math.tau) ** 2 * d2_q

    def test__cartesian_hessian__positive_phase__preserves_sine_sign(self) -> None:
        """Check the signed entry at k = π/8 against an analytic second derivative.

        In atomic units E_a = 1/4 hartree, so the conjugate pairs give
        H(k) = (1 + cos(2k) - sin(4k)/2)/4. Reversing the phase would flip
        the sine contribution to H'' = -cos(2k) + 2 sin(4k).

        The five-point estimate from PhysKit's evaluated blocks must agree
        within 1e-9 hartree bohr² absolute error after conversion from q to k.
        """
        actual: complex = self._entry_hessian(k=math.pi / 8, full=True)
        expected: float = 2.0 - math.sqrt(2.0) / 2.0
        assert actual == pytest.approx(expected=expected, rel=0.0, abs=self.atol)

    @pytest.mark.parametrize(
        argnames=("k", "expected_tail"),
        argvalues=(
            pytest.param(-math.pi / 8, -2.0, id="saturates-bound"),
            pytest.param(math.pi / 24, 1.0, id="partial-cancellation"),
        ),
    )
    def test__cartesian_hessian__pair_deletion__bounds_signed_change(
        self, *, k: float, expected_tail: float
    ) -> None:
        """Check the signed omitted entry and its triangle bound at two points.

        Subtract the retained five-point estimate from the full one. Allow
        2e-9 hartree bohr² for the two stencils, both when comparing with the
        signed analytic tail and when checking its bound of 2 hartree bohr².

        Parameters
        ----------
        k : float
            Cartesian wavenumber in inverse bohr.
        expected_tail : float
            Analytic 2 sin(4k) in hartree bohr², independent of the stencil.
        """
        tail: complex = self._entry_hessian(k=k, full=True) - self._entry_hessian(
            k=k, full=False
        )
        # Sum |R²| |C_00| over R = ±4 bohr with C_00 = ±i/16 hartree.
        bound: float = 2 * 4.0**2 * abs(0.0625j)
        tolerance: float = 2 * self.atol  # One stencil error per support.
        assert tail == pytest.approx(expected=expected_tail, rel=0.0, abs=tolerance)
        assert abs(tail) <= bound + tolerance
