"""Numerically verify a 3D mixed hopping Hessian in a synthetic skew cell.

KSD maps Cartesian wavevectors to fractional coordinates before PhysKit
synthesizes the Bloch matrices. Compare one fixed cell-gauge entry with the
analytic four-corner response and its omitted-pair bound. This entrywise
check makes no claim about band curvature, effective mass or material validity.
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
from ksdft2effmass.periodic.periodic3d.operators import Periodic3DBasisIdentity
from ksdft2effmass.periodic.periodic3d.rank2.models import (
    Periodic3DRank2BlockHoppingModel,
)
from ksdft2effmass.periodic3d.geometry import Periodic3DLatticeGeometry

pytestmark: list[pytest.MarkDecorator] = [
    pytest.mark.integration,
    pytest.mark.numerical_verification,
]


class TestSkewCellMixedHoppingHessian:
    """Compare full and retained Bloch entries on a shared Cartesian stencil."""

    def _models(
        self, *, geometry: Periodic3DLatticeGeometry
    ) -> tuple[DenseBlockHoppingModel, DenseBlockHoppingModel]:
        """Build both supports in the same orthonormal cell basis for one case.

        Parameters
        ----------
        geometry : Periodic3DLatticeGeometry
            Ordered primitive vectors in bohr, shared with the stencil.

        Returns
        -------
        tuple[DenseBlockHoppingModel, DenseBlockHoppingModel]
            KSD-admitted full and retained representations, in hartree. Only
            the pair at opposite labels (1, -1, 0) and (-1, 1, 0) is deleted.
        """
        unit: PhysicalUnit = PhysicalUnit(expression="hartree")
        basis: Periodic3DBasisIdentity = Periodic3DBasisIdentity(
            display_identifier="skew-cell",
            coordinates=(
                LabeledComponentBasisCoordinate(label="left"),
                LabeledComponentBasisCoordinate(label="right"),
            ),
        )
        kept: NDArray[np.complex128] = np.array(
            object=[[0, 1 / 8], [1 / 8, 0]], dtype=np.complex128
        )
        omitted: NDArray[np.complex128] = np.array(
            object=[[0, (1 - 1j) / 4], [-(1 + 1j) / 8, 0]], dtype=np.complex128
        )
        # Keep the provider's lexicographic order. The adjoint reverses the
        # displacement, so the two (0, 1) coefficients need not be conjugates.
        terms: tuple[DenseBlockHoppingTerm, ...] = tuple(
            DenseBlockHoppingTerm(
                displacement=LatticeDisplacement(
                    dimension=LatticeDimension.THREE, components=n
                ),
                coefficient=ComplexMatrixQuantity(magnitude=block, unit=unit),
            )
            for n, block in (
                ((-1, 1, 0), omitted.conj().T),
                ((0, 0, -1), kept.conj().T),
                ((0, 0, 1), kept),
                ((1, -1, 0), omitted),
            )
        )
        models: list[DenseBlockHoppingModel] = []
        for identifier, support in (("skew-full", terms), ("skew-kept", terms[1:3])):
            model: Periodic3DRank2BlockHoppingModel = Periodic3DRank2BlockHoppingModel(
                identifier=identifier,
                role=PeriodicModelRole.CONTROL_MODEL,
                geometry=geometry,
                basis=basis,
                representation=DenseBlockHoppingModel(
                    identifier=identifier,
                    dimension=LatticeDimension.THREE,
                    terms=support,
                    energy_unit=unit,
                    energy_reference="synthetic-zero",
                    basis_identifier="skew-cell",
                ),
            )
            representation: BaseBlockHoppingModel = model.block_hopping_model
            assert isinstance(representation, DenseBlockHoppingModel)
            models.append(representation)
        return models[0], models[1]

    def _mixed_entry(
        self, *, sample: DenseBlockHoppingBlochEvaluation, h: float
    ) -> complex:
        """Extract the centered mixed difference for one sampled support.

        Parameters
        ----------
        sample : DenseBlockHoppingBlochEvaluation
            Four matrices in (++,+-,-+,--) order in the fixed cell basis.
        h : float
            Cartesian step along each active axis in inverse bohr.

        Returns
        -------
        complex
            Finite-step estimate for entry (0, 1) in hartree bohr².
        """
        pp: np.complex128
        pm: np.complex128
        mp: np.complex128
        mm: np.complex128
        pp, pm, mp, mm = (block.magnitude[0, 1] for block in sample.bloch_matrices)
        return complex(((pp - pm) - (mp - mm)) / (4 * h**2))

    @pytest.mark.parametrize(
        argnames=("axes", "weight", "lengths"),
        argvalues=(
            # A(1,-1,0) = (3,-2,1) bohr. Using the integer label as a
            # Cartesian vector would incorrectly set both z derivatives to zero.
            pytest.param((0, 1), 6.0, (3.0, 2.0), id="xy"),
            pytest.param((0, 2), -3.0, (3.0, 1.0), id="xz"),
            pytest.param((1, 2), 2.0, (2.0, 1.0), id="yz"),
        ),
    )
    @pytest.mark.parametrize(
        argnames=("center", "pair_value", "bound_fraction"),
        argvalues=(
            # At q = (3/16,-1/16,0), the omitted phases are +i and -i.
            # At the origin the two terms oppose, leaving one third of the bound.
            pytest.param(
                (math.pi / 8, -math.pi / 12, -math.pi / 24),
                3 * (1 + 1j) / 8,
                1.0,
                id="aligned",
            ),
            pytest.param(
                (0.0, 0.0, 0.0), (1 - 1j) / 8, 1 / 3, id="partial-cancellation"
            ),
        ),
    )
    def test__mixed_entry__pair_deletion__matches_signed_tail_and_bound(
        self,
        *,
        axes: tuple[int, int],
        weight: float,
        lengths: tuple[float, float],
        center: tuple[float, float, float],
        pair_value: complex,
        bound_fraction: float,
    ) -> None:
        """Check the signed full-minus-retained derivative and its entrywise bound.

        Sample both supports with PhysKit at four physical offsets converted by
        KSD. Each phase contributes its exact derivative times two sinc factors.
        Compare both stencils to that finite-step oracle, then test the signed
        tail against its limit with the bias separate from binary64 roundoff.
        The triangle bound applies to the omitted entry, not an eigenvalue.

        Parameters
        ----------
        axes : tuple[int, int]
            Cartesian component indices in x, y, z order.
        weight : float
            Negative product of the two signed omitted projections in bohr².
        lengths : tuple[float, float]
            Absolute values of those projections in bohr.
        center : tuple[float, float, float]
            Physical stencil center in inverse bohr.
        pair_value : complex
            Analytic omitted (0, 1) entry at the center in hartree, before
            multiplying by the derivative weight.
        bound_fraction : float
            Fraction of the entrywise bound attained in the derivative limit.
        """
        geometry: Periodic3DLatticeGeometry = Periodic3DLatticeGeometry(
            primitive_basis_rows=((3.0, 0.0, 1.0), (0.0, 2.0, 1.0), (0.0, -1.0, 1.0)),
            lattice_unit=PhysicalUnit(expression="bohr"),
        )
        # Offset k before conversion to q = Aᵀk/(2π); a fractional-axis
        # difference would differentiate a different function on this cell.
        h: float = 2.0**-10
        directions: NDArray[np.float64] = np.eye(N=3, dtype=np.float64)
        points: NDArray[np.float64] = np.asarray(
            a=[
                geometry.reduced_coordinates(
                    bloch_wavevector=VectorQuantity(
                        magnitude=np.asarray(a=center)
                        + da * directions[axes[0]]
                        + db * directions[axes[1]],
                        unit=PhysicalUnit(expression="1 / bohr"),
                    )
                )
                for da in (h, -h)
                for db in (h, -h)
            ],
            dtype=np.float64,
        )
        full: DenseBlockHoppingBlochEvaluation
        retained: DenseBlockHoppingBlochEvaluation
        full, retained = DenseBlockHoppingBlochEvaluator().evaluate_family(
            models=self._models(geometry=geometry),
            fractional_wave_vectors=MatrixQuantity(magnitude=points, unit=Unitless()),
        )
        full_d: complex = self._mixed_entry(sample=full, h=h)
        kept_d: complex = self._mixed_entry(sample=retained, h=h)
        tail: complex = full_d - kept_d

        # A(0,0,1) = (1,1,1) bohr has phase one at both centers. Each
        # retained derivative is -1/4 hartree bohr² before the stencil bias.
        kept_step: float = -0.25 * (math.sin(h) / h) ** 2
        expected_tail: complex = weight * pair_value
        u: float = h * lengths[0]
        v: float = h * lengths[1]
        tail_step: complex = expected_tail * (math.sin(u) / u) * (math.sin(v) / v)
        # Allow 1e-14 hartree per unit-scale binary64 sample. Four corners
        # divided by 4h² amplify this test allowance by h^-2 per support.
        roundoff: float = 1.0e-14 / h**2
        assert kept_d == pytest.approx(expected=kept_step, rel=0, abs=roundoff)
        assert full_d == pytest.approx(
            expected=kept_step + tail_step, rel=0, abs=roundoff
        )

        # For these small arguments, 1 - sinc(u)sinc(v) ≤ (u²+v²)/6.
        # The retained terms cancel exactly in the analytic stencil difference.
        kept_bias: float = h**2 / 12
        tail_bias: float = abs(expected_tail) * (u**2 + v**2) / 6
        assert kept_d == pytest.approx(expected=-0.25, rel=0, abs=kept_bias + roundoff)
        assert full_d == pytest.approx(
            expected=-0.25 + expected_tail, rel=0, abs=kept_bias + tail_bias + roundoff
        )
        assert tail == pytest.approx(
            expected=expected_tail, rel=0, abs=tail_bias + 2 * roundoff
        )
        # The omitted entry moduli are √2/4 and √2/8 hartree. The finite
        # stencil only attenuates this pair, so no bias allowance is needed here.
        bound: float = abs(weight) * 3 * math.sqrt(2) / 8
        assert abs(tail) <= bound + 2 * roundoff
        assert abs(tail) == pytest.approx(
            expected=bound_fraction * bound, rel=0, abs=tail_bias + 2 * roundoff
        )
