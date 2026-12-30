"""Numerically verify mixed spectral curvature for a synthetic two-level model.

In a fixed orthonormal cell basis, H = (1 - cos(x + y)) I + [[-1, f], [f*, 1]]
in hartree, with f = (1+i) sin(x) + (2+i) sin(y). The Cartesian phases x, y
are k_x, k_y times one bohr. The ordered roots differ by 2 sqrt(1 + |f|²),
so neither branch crosses the other. This finite example does not prove a
general Hessian formula or establish an effective mass or material property.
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
from projectkoios.physkit.solidstate.tb.bands import (
    BlockHoppingBandEvaluation,
    BlockHoppingBandEvaluator,
    BlockHoppingBandTolerance,
)
from projectkoios.physkit.units import (
    ComplexMatrixQuantity,
    MatrixQuantity,
    PhysicalUnit,
    ScalarQuantity,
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


class TestMixedSpectralHessian:
    """Compare KSD and PhysKit matrix samples and ordered bands with exact oracles."""

    def _model(self) -> Periodic2DRank2BlockHoppingModel:
        """Construct the ordinary-lattice control shared by both checks.

        Returns
        -------
        Periodic2DRank2BlockHoppingModel
            Hermitian seven-term model in the origin eigenbasis held fixed at all k.
        """
        unit: PhysicalUnit = PhysicalUnit(expression="hartree")
        # With exp(+i k·R), each positive sine block carries a factor 1/(2i).
        x: NDArray[np.complex128] = np.array(
            object=[[0, 0.5 - 0.5j], [-0.5 - 0.5j, 0]], dtype=np.complex128
        )
        y: NDArray[np.complex128] = np.array(
            object=[[0, 0.5 - 1j], [-0.5 - 1j, 0]], dtype=np.complex128
        )
        diagonal: NDArray[np.complex128] = -0.5 * np.eye(N=2, dtype=np.complex128)
        onsite: NDArray[np.complex128] = np.array(
            object=[[0, 0], [0, 2]], dtype=np.complex128
        )
        # The two diagonal translations generate -cos(x+y) I. Keep the provider's
        # lexicographic displacement order and both members of every adjoint pair.
        terms: tuple[DenseBlockHoppingTerm, ...] = tuple(
            DenseBlockHoppingTerm(
                displacement=LatticeDisplacement(
                    dimension=LatticeDimension.TWO, components=n
                ),
                coefficient=ComplexMatrixQuantity(magnitude=block, unit=unit),
            )
            for n, block in (
                ((-1, -1), diagonal),
                ((-1, 0), x.conj().T),
                ((0, -1), y.conj().T),
                ((0, 0), onsite),
                ((0, 1), y),
                ((1, 0), x),
                ((1, 1), diagonal),
            )
        )
        return Periodic2DRank2BlockHoppingModel(
            identifier="synthetic-mixed-spectrum",
            role=PeriodicModelRole.CONTROL_MODEL,
            geometry=Periodic2DLatticeGeometry(
                primitive_basis_rows=((1.0, 0.0), (0.0, 1.0)),
                lattice_unit=PhysicalUnit(expression="bohr"),
            ),
            basis=Periodic2DBasisIdentity(
                display_identifier="fixed-cell",
                coordinates=(
                    LabeledComponentBasisCoordinate(label="lower-at-origin"),
                    LabeledComponentBasisCoordinate(label="upper-at-origin"),
                ),
            ),
            representation=DenseBlockHoppingModel(
                identifier="synthetic-mixed-spectrum",
                dimension=LatticeDimension.TWO,
                terms=terms,
                energy_unit=unit,
                energy_reference="synthetic-zero",
                basis_identifier="fixed-cell",
            ),
        )

    def _evaluate(self, *, h: float) -> BlockHoppingBandEvaluation:
        """Evaluate four Cartesian corners, the origin and two positive axis probes.

        Parameters
        ----------
        h : float
            Corner offset in inverse bohr along each Cartesian axis.

        Returns
        -------
        BlockHoppingBandEvaluation
            Correlated matrices and ascending spectra, in the specified point order.
        """
        model: Periodic2DRank2BlockHoppingModel = self._model()
        representation: BaseBlockHoppingModel = model.block_hopping_model
        assert isinstance(representation, DenseBlockHoppingModel)
        # Convert each physical k to q = Aᵀ k/(2π) before the provider's Bloch sum.
        points: NDArray[np.float64] = np.asarray(
            a=[
                model.lattice_geometry.reduced_coordinates(
                    bloch_wavevector=VectorQuantity(
                        magnitude=np.array(object=k),
                        unit=PhysicalUnit(expression="1 / bohr"),
                    )
                )
                for k in (
                    (h, h),
                    (h, -h),
                    (-h, h),
                    (-h, -h),
                    (0.0, 0.0),
                    (math.pi / 2, 0.0),
                    (0.0, math.pi / 2),
                )
            ],
            dtype=np.float64,
        )
        return BlockHoppingBandEvaluator().evaluate(
            model=representation,
            fractional_wave_vectors=MatrixQuantity(magnitude=points, unit=Unitless()),
            tolerance=BlockHoppingBandTolerance(
                hermiticity_absolute=ScalarQuantity(
                    magnitude=1.0e-14, unit=PhysicalUnit(expression="hartree")
                ),
                hermiticity_relative=0.0,
            ),
        )

    def test__mixed_response__fixed_basis__separates_direct_and_interband_terms(
        self,
    ) -> None:
        """Resolve the two contributions without differentiating moving eigenvectors.

        Check the complex samples and origin energies within 1e-14 hartree.
        The diagonal mixed stencil has bias at most h²/3 from +1. The two
        pure sine slopes give interband terms -3 and +3 within 1e-13 hartree
        bohr². Energies alone would not detect conjugating both coefficients.
        """
        h: float = 2.0**-9
        result: BlockHoppingBandEvaluation = self._evaluate(h=h)
        blocks: NDArray[np.complex128] = np.stack(
            arrays=[
                matrix.magnitude for matrix in result.bloch_evaluation.bloch_matrices
            ]
        )
        energies: NDArray[np.float64] = result.band_energies.magnitude[4]
        np.testing.assert_allclose(
            actual=energies, desired=[-1, 1], rtol=0, atol=1.0e-14
        )
        expected_blocks: NDArray[np.complex128] = np.array(
            object=[
                [[-1, 0], [0, 1]],
                [[0, 1 + 1j], [1 - 1j, 2]],
                [[0, 2 + 1j], [2 - 1j, 2]],
            ],
            dtype=np.complex128,
        )
        np.testing.assert_allclose(
            actual=blocks[4:], desired=expected_blocks, rtol=0, atol=1.0e-14
        )
        # Project the mixed difference onto the fixed eigenvectors at zero.
        direct: NDArray[np.complex128] = np.diagonal(
            a=(blocks[0] - blocks[1] - blocks[2] + blocks[3]) / (4 * h**2)
        )
        np.testing.assert_allclose(
            actual=direct, desired=[1, 1], rtol=0, atol=h**2 / 3 + 1.0e-14 / h**2
        )

        # For a single sine the π/2 sample equals its slope at zero in these
        # units. Re[(1+i)(2-i)] = 3; omitting conjugation would instead give 1.
        product: float = float((blocks[5, 0, 1] * blocks[6, 1, 0]).real)
        interband: NDArray[np.float64] = 2 * product / (energies - energies[::-1])
        np.testing.assert_allclose(
            actual=interband, desired=[-3, 3], rtol=0, atol=1.0e-13
        )

    @pytest.mark.parametrize(
        argnames="h",
        argvalues=(
            pytest.param(2.0**-9, id="coarse"),
            pytest.param(2.0**-10, id="fine"),
        ),
    )
    def test__ordered_bands__mixed_stencil__matches_both_signed_curvatures(
        self, *, h: float
    ) -> None:
        """Check the mixed derivative of each ordered root, not its matrix diagonal.

        The exact roots are 1 - cos(x+y) ± sqrt(1 + |f|²). Require the evaluated
        stencil to match the finite-step oracle within 1e-14/h² hartree bohr²,
        then allow a separate 12h² bias from the limiting values +1 ± 3.

        Parameters
        ----------
        h : float
            Cartesian step in inverse bohr, halved for the second check.
        """
        energies: NDArray[np.float64] = self._evaluate(h=h).band_energies.magnitude
        mixed: NDArray[np.float64] = (
            (energies[0] - energies[1]) - (energies[2] - energies[3])
        ) / (4 * h**2)
        # Like and unlike corner signs give |f|² = 13 sin²(h) and sin²(h).
        # Rationalize the root difference to avoid subtracting nearby energies.
        u: float = math.sin(h) ** 2
        root_sum: float = math.sqrt(1 + 13 * u) + math.sqrt(1 + u)
        oracle: NDArray[np.float64] = (u / h**2) * np.array(
            object=[1 - 6 / root_sum, 1 + 6 / root_sum]
        )
        # Four unit-scale binary64 energy errors of 1e-14 divided by 4h².
        roundoff: float = 1.0e-14 / h**2
        np.testing.assert_allclose(actual=mixed, desired=oracle, rtol=0, atol=roundoff)
        # 1 - u/h² ≤ h²/3 and 0 ≤ root_sum - 2 ≤ 7h², so the absolute
        # bias is at most (4/3 + 21/2) h² for either root, below 12h².
        np.testing.assert_allclose(
            actual=mixed, desired=[-2, 4], rtol=0, atol=12 * h**2 + roundoff
        )
