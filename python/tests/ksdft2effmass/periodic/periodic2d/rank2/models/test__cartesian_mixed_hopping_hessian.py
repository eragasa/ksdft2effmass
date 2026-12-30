"""Numerically verify a synthetic mixed Cartesian hopping Hessian and its tail.

For the KSD column basis A, R = A n and q = Aᵀ k / (2π), so PhysKit's
exp(2π i q·n) is exp(i k·R). Formal CM-BLOCH-JET-THM-001 weights each
entry by -R_x R_y; CM-BLOCH-JET-THM-002 bounds the omitted entry sum.
This finite check makes no eigenvalue, effective-mass or material claim.
"""

from __future__ import annotations

import math

import numpy as np
import pytest
from numpy.typing import NDArray
from projectkoios.physkit.periodic.lattice.finite_domain import (
    LatticeDimension,
    LatticeDisplacement,
)
from projectkoios.physkit.periodic.lattice.hopping import (
    BaseBlockHoppingModel,
    DenseBlockHoppingModel,
    DenseBlockHoppingTerm,
)
from projectkoios.physkit.solidstate.tb.bloch import (
    DenseBlockHoppingBlochEvaluation,
    DenseBlockHoppingBlochEvaluator,
)
from projectkoios.physkit.units import (
    ComplexMatrixQuantity,
    MatrixQuantity,
    PhysicalUnit,
    Unitless,
    VectorQuantity,
)

from ksdft2effmass.periodic.models import PeriodicModelRole
from ksdft2effmass.periodic.operators import LabeledComponentBasisCoordinate
from ksdft2effmass.periodic.periodic2d.operators import Periodic2DBasisIdentity
from ksdft2effmass.periodic.periodic2d.rank2.models import (
    Periodic2DRank2BlockHoppingModel,
)
from ksdft2effmass.periodic2d.geometry import Periodic2DLatticeGeometry

pytestmark: list[pytest.MarkDecorator] = [
    pytest.mark.integration,
    pytest.mark.numerical_verification,
]


class TestCartesianMixedHoppingHessian:
    """Compare the KSD model's evaluated (0, 1) entry with a two-pair oracle."""

    def _term(
        self, *, n: tuple[int, int], upper: complex, lower: complex
    ) -> DenseBlockHoppingTerm:
        """Build one fixed off-diagonal block for the mixed stencil.

        Parameters
        ----------
        n : tuple[int, int]
            Integer displacement in the ordered primitive basis.
        upper, lower : complex
            Entries (0, 1) and (1, 0) in hartree.

        Returns
        -------
        DenseBlockHoppingTerm
            One ordinary-lattice term; its adjoint partner is supplied separately.
        """
        return DenseBlockHoppingTerm(
            displacement=LatticeDisplacement(
                dimension=LatticeDimension.TWO, components=n
            ),
            coefficient=ComplexMatrixQuantity(
                magnitude=np.array(
                    object=[[0, upper], [lower, 0]], dtype=np.complex128
                ),
                unit=PhysicalUnit(expression="hartree"),
            ),
        )

    def _mixed_entry(self, *, terms: tuple[DenseBlockHoppingTerm, ...]) -> complex:
        """Sample one support at the four Cartesian corners around (π/6, -π/18).

        Parameters
        ----------
        terms : tuple[DenseBlockHoppingTerm, ...]
            Full or retained pairs in the same cell basis and energy reference.

        Returns
        -------
        complex
            Centered mixed derivative estimate in hartree bohr².
        """
        identifier: str = f"synthetic-mixed-{len(terms)}-terms"
        model: Periodic2DRank2BlockHoppingModel = Periodic2DRank2BlockHoppingModel(
            identifier=identifier,
            role=PeriodicModelRole.CONTROL_MODEL,
            geometry=Periodic2DLatticeGeometry(
                primitive_basis_rows=((3.0, 1.0), (0.0, 3.0)),
                lattice_unit=PhysicalUnit(expression="bohr"),
            ),
            basis=Periodic2DBasisIdentity(
                display_identifier="synthetic-cell",
                coordinates=(
                    LabeledComponentBasisCoordinate(label="left"),
                    LabeledComponentBasisCoordinate(label="right"),
                ),
            ),
            representation=DenseBlockHoppingModel(
                identifier=identifier,
                dimension=LatticeDimension.TWO,
                terms=terms,
                energy_unit=PhysicalUnit(expression="hartree"),
                energy_reference="synthetic-zero",
                basis_identifier="synthetic-cell",
            ),
        )
        representation: BaseBlockHoppingModel = model.block_hopping_model
        assert isinstance(representation, DenseBlockHoppingModel)
        # Shift physical axes before conversion: the reduced axes are not Cartesian.
        h: float = 2.0**-12  # inverse bohr
        points: NDArray[np.float64] = np.asarray(
            a=[
                model.lattice_geometry.reduced_coordinates(
                    bloch_wavevector=VectorQuantity(
                        magnitude=np.array(
                            object=[math.pi / 6 + dx, -math.pi / 18 + dy]
                        ),
                        unit=PhysicalUnit(expression="1 / bohr"),
                    )
                )
                for dx in (h, -h)
                for dy in (h, -h)
            ],
            dtype=np.float64,
        )
        evaluation: DenseBlockHoppingBlochEvaluation = (
            DenseBlockHoppingBlochEvaluator().evaluate(
                model=representation,
                fractional_wave_vectors=MatrixQuantity(
                    magnitude=points, unit=Unitless()
                ),
            )
        )
        pp: np.complex128
        pm: np.complex128
        mp: np.complex128
        mm: np.complex128
        pp, pm, mp, mm = (block.magnitude[0, 1] for block in evaluation.bloch_matrices)
        return complex(((pp - pm) - (mp - mm)) / (4 * h**2))

    def test__mixed_entry__pair_deletion__saturates_complex_tail_bound(self) -> None:
        """Verify the complex xy derivative and a sharp omitted-entry bound.

        At the stencil center the retained pair has phase one. The two omitted
        phases are +i and -i, so their weighted (0, 1) entries add in phase.
        The four-corner estimate must match the full derivative within 6e-7
        hartree bohr². Allow twice that absolute error in the difference of
        two stencils, whose analytic value 9(1+i)/4 saturates the bound.
        """
        # A(0,1) = (1,3) bohr: -R_x R_y = -3, giving -3(1/8 + 1/8).
        retained: tuple[DenseBlockHoppingTerm, ...] = (
            self._term(n=(0, -1), upper=0.125, lower=0.125),
            self._term(n=(0, 1), upper=0.125, lower=0.125),
        )
        # A(1,-1) = (2,-3) bohr: -R_x R_y = +6, not -4 or -9.
        # Insert the unchanged retained terms in PhysKit's displacement order.
        inventory: tuple[DenseBlockHoppingTerm, ...] = (
            self._term(n=(-1, 1), upper=(-1 + 1j) / 8, lower=(1 + 1j) / 4),
            *retained,
            self._term(n=(1, -1), upper=(1 - 1j) / 4, lower=(-1 - 1j) / 8),
        )
        full: complex = self._mixed_entry(terms=inventory)
        tail: complex = full - self._mixed_entry(terms=retained)
        # 6 [i(1-i)/4 - i(-1+i)/8] = 9(1+i)/4 hartree bohr².
        expected_tail: complex = 2.25 + 2.25j
        bound: float = abs(2 * -3) * (abs((1 - 1j) / 4) + abs((-1 + 1j) / 8))

        # Each phase acquires sinc(h R_x) sinc(h R_y). At h = 2^-12 the
        # absolute error is ≤ h² (0.75·10 + 3.19·13)/6 < 4.9e-7 hartree bohr².
        # Allow binary64 cancellation at scale h^-2 once for each stencil.
        atol: float = 6.0e-7
        assert full == pytest.approx(expected=-0.75 + expected_tail, rel=0, abs=atol)
        assert tail == pytest.approx(expected=expected_tail, rel=0, abs=2 * atol)
        assert abs(tail) <= bound + 2 * atol
