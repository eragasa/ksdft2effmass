"""Numerically distinguish isolated-band curvature from entrywise curvature.

This synthetic agreement test uses KSD's 2D rank-two model and PhysKit's ordered
spectrum along k = (t, 0). It makes no claim for degeneracies, effective masses
or material Hamiltonians.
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


class TestIsolatedBandCurvature:
    """Compare full and support-truncated lower bands with a two-level oracle."""

    def _model(
        self,
        *,
        geometry: Periodic2DLatticeGeometry,
        d: float,
        amplitudes: tuple[float, ...],
    ) -> DenseBlockHoppingModel:
        """Build Hermitian sine pairs around the fixed onsite block.

        Parameters
        ----------
        geometry : Periodic2DLatticeGeometry
            Common direct basis in bohr for both supports.
        d : float
            Positive half-gap in hartree.
        amplitudes : tuple[float, ...]
            Signed sine amplitudes in hartree for successive positive indices
            (1, 0), (2, 0). The empty tuple selects only the onsite block.

        Returns
        -------
        DenseBlockHoppingModel
            Dense representation admitted by the KSD rank-two control model.
        """
        unit: PhysicalUnit = PhysicalUnit(expression="hartree")
        identifier: str = f"sine-d{d}-amplitudes-{amplitudes}"
        # exp(+i k·R) requires -i v/2 at +R and its adjoint at -R.
        positive: tuple[complex, ...] = tuple(-0.5j * v for v in amplitudes)
        coupling: tuple[complex, ...] = (
            *(c.conjugate() for c in reversed(positive)),
            0j,
            *positive,
        )
        terms: tuple[DenseBlockHoppingTerm, ...] = tuple(
            DenseBlockHoppingTerm(
                displacement=LatticeDisplacement(
                    dimension=LatticeDimension.TWO, components=(n, 0)
                ),
                coefficient=ComplexMatrixQuantity(
                    magnitude=np.array(
                        object=[[-d, 0], [0, d]] if n == 0 else [[0, c], [c, 0]],
                        dtype=np.complex128,
                    ),
                    unit=unit,
                ),
            )
            for n, c in enumerate(coupling, start=-len(positive))
        )
        model: Periodic2DRank2BlockHoppingModel = Periodic2DRank2BlockHoppingModel(
            identifier=identifier,
            role=PeriodicModelRole.CONTROL_MODEL,
            geometry=geometry,
            basis=Periodic2DBasisIdentity(
                display_identifier="sine-cell",
                coordinates=(
                    LabeledComponentBasisCoordinate(label="left"),
                    LabeledComponentBasisCoordinate(label="right"),
                ),
            ),
            representation=DenseBlockHoppingModel(
                identifier=identifier,
                dimension=LatticeDimension.TWO,
                terms=terms,
                energy_unit=unit,
                energy_reference="sine-zero",
                basis_identifier="sine-cell",
            ),
        )
        representation: BaseBlockHoppingModel = model.block_hopping_model
        assert isinstance(representation, DenseBlockHoppingModel)
        return representation

    def _stencil(
        self, *, d: float, amplitudes: tuple[float, ...], h: float
    ) -> tuple[
        BlockHoppingBandEvaluation, BlockHoppingBandEvaluation, NDArray[np.float64]
    ]:
        """Evaluate the same five Cartesian points before and after pair deletion.

        Parameters
        ----------
        d : float
            Common positive half-gap in hartree.
        amplitudes : tuple[float, ...]
            Full sine amplitudes in hartree. Only the last pair is removed.
        h : float
            Cartesian step along x in inverse bohr.

        Returns
        -------
        tuple
            Full and retained spectra with their Bloch matrices, and centered
            second-difference weights in bohr² for these samples only.
        """
        geometry: Periodic2DLatticeGeometry = Periodic2DLatticeGeometry(
            primitive_basis_rows=((2.0, 0.0), (1.0, 3.0)),
            lattice_unit=PhysicalUnit(expression="bohr"),
        )
        points: NDArray[np.float64] = np.asarray(
            a=[
                geometry.reduced_coordinates(
                    bloch_wavevector=VectorQuantity(
                        magnitude=np.array(object=[j * h, 0.0]),
                        unit=PhysicalUnit(expression="1 / bohr"),
                    )
                )
                for j in (-2, -1, 0, 1, 2)
            ],
            dtype=np.float64,
        )
        # The same evaluated matrices supply the entry and ascending-band checks.
        # 1e-14 hartree allows binary64 noise on unit-scale energies, not a gap.
        full: BlockHoppingBandEvaluation
        retained: BlockHoppingBandEvaluation
        full, retained = BlockHoppingBandEvaluator().evaluate_family(
            models=(
                self._model(geometry=geometry, d=d, amplitudes=amplitudes),
                self._model(geometry=geometry, d=d, amplitudes=amplitudes[:-1]),
            ),
            fractional_wave_vectors=MatrixQuantity(magnitude=points, unit=Unitless()),
            tolerance=BlockHoppingBandTolerance(
                hermiticity_absolute=ScalarQuantity(
                    magnitude=1.0e-14, unit=PhysicalUnit(expression="hartree")
                ),
                hermiticity_relative=0.0,
            ),
        )
        weights: NDArray[np.float64] = np.array(object=[-1, 16, -30, 16, -1]) / (
            12 * h**2
        )
        return full, retained, weights

    @pytest.mark.parametrize(
        argnames="d",
        argvalues=(
            pytest.param(0.5, id="unit-gap"),
            pytest.param(1.0, id="double-gap"),
        ),
    )
    def test__lower_band__sine_coupling__curves_band_but_not_entries(
        self, *, d: float
    ) -> None:
        """Check signed curvature at zero before and after deleting the pair.

        For d > 0 the lower root of the characteristic polynomial is
        -sqrt(d² + v² sin²(rt)). Its separation is at least 2d and its second
        derivative at zero is -(vr)²/d, even though H''(0) is the zero matrix.
        Deleting the pair leaves a flat lower band.

        Check the gap and signed coupling within 1e-14 hartree. Compare the
        five-point derivatives of the evaluated matrices and ordered lower
        energies with their analytic values within 3e-9 hartree bohr².

        Parameters
        ----------
        d : float
            Positive half-gap in hartree; doubling it halves the curvature.
        """
        r: float = 2.0  # x projection of R = (2, 1) bohr, not its norm
        v: float = 0.5  # hartree
        h: float = 2.0**-9  # inverse bohr
        full: BlockHoppingBandEvaluation
        onsite: BlockHoppingBandEvaluation
        weights: NDArray[np.float64]
        full, onsite, weights = self._stencil(d=d, amplitudes=(v,), h=h)
        energies: NDArray[np.float64] = full.band_energies.magnitude
        assert energies[2, 1] - energies[2, 0] == pytest.approx(
            expected=2 * d, rel=0, abs=1.0e-14
        )
        matrices: NDArray[np.complex128] = np.stack(
            arrays=[block.magnitude for block in full.bloch_evaluation.bloch_matrices]
        )
        # Eigenvalues alone would not detect a reversed sine coupling.
        assert matrices[3, 0, 1] == pytest.approx(
            expected=v * math.sin(r * h), rel=0, abs=1.0e-14
        )

        # Subtract the center before weighting to cancel constant offsets exactly.
        # For the lower root the t^6 coefficient has magnitude at most 5.38
        # (d = 0.5), giving leading five-point error 8·5.38·h^4 < 6.3e-10.
        # Allow also for binary64 spectral noise amplified by h^-2, in hartree bohr².
        atol: float = 3.0e-9
        np.testing.assert_allclose(
            actual=np.einsum("i,ijk->jk", weights, matrices - matrices[2]),
            desired=np.zeros(shape=(2, 2)),
            rtol=0,
            atol=atol,
        )
        assert weights @ (energies[:, 0] - energies[2, 0]) == pytest.approx(
            expected=-((v * r) ** 2) / d, rel=0, abs=atol
        )
        flat: NDArray[np.float64] = onsite.band_energies.magnitude[:, 0]
        assert weights @ (flat - flat[2]) == pytest.approx(expected=0, rel=0, abs=atol)

    @pytest.mark.parametrize(
        argnames=("d", "w", "expected_change"),
        argvalues=(
            pytest.param(1.0, 0.125, -1.25, id="reinforcing-slopes"),
            pytest.param(1.0, -0.125, 0.75, id="opposing-slopes"),
            pytest.param(2.0, 0.125, -0.625, id="double-gap"),
            # Both the slope ceiling and half-gap floor are strict here.
            pytest.param(1.25, 7 / 64, -273 / 320, id="loose-bound-reinforcing"),
            pytest.param(1.25, -7 / 64, 35 / 64, id="loose-bound-opposing"),
        ),
    )
    def test__lower_band__omitted_slope__bounds_curvature_change(
        self, *, d: float, w: float, expected_change: float
    ) -> None:
        """Check a local bound for two sine pairs with an unchanged gap at zero.

        For coupling f(t) = sin(2t)/2 + w sin(4t), the lower root is
        -sqrt(d² + f(t)²). Since f(0) = 0, its curvature is -f'(0)²/d.
        With retained slope s = 1 and omitted slope b = 4w, full minus
        retained curvature is -(2sb + b²)/d. This is not an entrywise bound.
        For |b| ≤ B and d ≥ d_min > 0 the same cases share the upper bound
        B(2|s| + B)/d_min on the absolute change.

        Require both center matrices to match the same diagonal within 1e-14
        hartree. Allow 6e-9 hartree bohr² for the difference of two five-point
        estimates against the signed change and the tighter slope bound.

        Parameters
        ----------
        d : float
            Common positive half-gap in hartree.
        w : float
            Signed second-pair amplitude in hartree.
        expected_change : float
            Analytic signed curvature change in hartree bohr².
        """
        full: BlockHoppingBandEvaluation
        retained: BlockHoppingBandEvaluation
        weights: NDArray[np.float64]
        full, retained, weights = self._stencil(d=d, amplitudes=(0.5, w), h=2.0**-9)
        # The same onsite splitting and zero coupling at t=0 are essential.
        for sample in (full, retained):
            np.testing.assert_allclose(
                actual=sample.bloch_evaluation.bloch_matrices[2].magnitude,
                desired=[[-d, 0], [0, d]],
                rtol=0,
                atol=1.0e-14,
            )
        lower: NDArray[np.float64] = full.band_energies.magnitude[:, 0]
        kept: NDArray[np.float64] = retained.band_energies.magnitude[:, 0]
        change: float = float(weights @ ((lower - lower[2]) - (kept - kept[2])))

        # The ±4 bohr pair contributes at most 2·4·|w/2| to the slope.
        retained_slope: float = 0.5 * 2
        omitted_slope: float = 2 * 4 * abs(w / 2)
        bound: float = (2 * abs(retained_slope) + omitted_slope) * omitted_slope / d

        # Supplied limits on the slope (not amplitude) and half-gap (not gap).
        slope_limit: float = 0.5  # hartree bohr
        half_gap_floor: float = 1.0  # hartree
        assert omitted_slope <= slope_limit and d >= half_gap_floor
        budget: float = (
            slope_limit * (2 * abs(retained_slope) + slope_limit) / half_gap_floor
        )
        assert bound <= budget

        # For d ≥ 1, |[t^6]E| is largest for f = 1.5t - 2t³ + 1.2t⁵ + ...
        # at d = 1, below 7.9. Thus 8·7.9·h^4 < 9.2e-10. Include roundoff for
        # each stencil separately from the analytic support-deletion bound.
        tolerance: float = 2 * 3.0e-9
        assert change == pytest.approx(expected=expected_change, rel=0, abs=tolerance)
        assert abs(change) <= bound + tolerance

    @pytest.mark.parametrize(
        argnames=("w", "expected_full", "expected_change"),
        argvalues=(
            pytest.param(1 / 8, -9 / 4, 5 / 9, id="reinforcing-slopes"),
            pytest.param(-1 / 8, -1 / 4, -3.0, id="opposing-slopes"),
            pytest.param(-15 / 64, -1 / 256, -255.0, id="near-cancellation"),
        ),
    )
    def test__lower_band__reciprocal_curvature__respects_slope_margin(
        self, *, w: float, expected_full: float, expected_change: float
    ) -> None:
        """Bound the signed change of scalar reciprocal curvature at zero.

        For d = 1 and f(t) = sin(2t)/2 + w sin(4t), the lower root gives
        κ_F = -(1 + 4w)² and κ_S = -1 after removing the second pair.
        Compare the two inverted five-point estimates with the signed oracle
        and the absolute bound, propagating each curvature error separately.
        This line derivative is not a mass or a tensor inverse.

        Parameters
        ----------
        w : float
            Signed second-pair amplitude in hartree.
        expected_full : float
            Analytic full curvature in hartree bohr².
        expected_change : float
            Analytic 1/κ_F - 1/κ_S in hartree⁻¹ bohr⁻².
        """
        d: float = 1.0
        s: float = 0.5 * 2  # retained slope in hartree bohr
        slope_budget: float = abs(4 * w)
        assert slope_budget < abs(s)
        full: BlockHoppingBandEvaluation
        retained: BlockHoppingBandEvaluation
        weights: NDArray[np.float64]
        full, retained, weights = self._stencil(d=d, amplitudes=(0.5, w), h=2.0**-9)
        lower: NDArray[np.float64] = full.band_energies.magnitude[:, 0]
        kept: NDArray[np.float64] = retained.band_energies.magnitude[:, 0]
        k_full: float = float(weights @ (lower - lower[2]))
        k_kept: float = float(weights @ (kept - kept[2]))

        # The same 3e-9 hartree bohr² stencil allowance applies: the t^6
        # coefficient magnitude stays below 7.9 for these three lower roots.
        eps: float = 3.0e-9
        assert k_full == pytest.approx(expected=expected_full, rel=0, abs=eps)
        assert k_kept == pytest.approx(expected=-1.0, rel=0, abs=eps)
        # Both numerical curvature intervals must exclude zero before inversion.
        assert abs(k_full) > eps and abs(k_kept) > eps
        change: float = 1 / k_full - 1 / k_kept

        # |1/κ̂ - 1/κ| ≤ eps / (|κ| (|κ| - eps)). Near cancellation the
        # full term amplifies eps by about 256². Allow also for binary64
        # division, subtraction and rounding the rational oracle.
        magnitude: float = abs(expected_full)
        assert eps < magnitude and eps < 1.0
        tolerance: float = (
            eps / (magnitude * (magnitude - eps))
            + eps / (1 - eps)
            + 4 * math.ulp(max(1.0, abs(expected_change)))
        )
        bound: float = d * (1 / (abs(s) - slope_budget) ** 2 - 1 / abs(s) ** 2)
        assert change == pytest.approx(expected=expected_change, rel=0, abs=tolerance)
        assert abs(change) <= bound + tolerance

    def test__lower_band__slope_cancellation__leaves_gap_but_no_reciprocal(
        self,
    ) -> None:
        """Check that a gapped lower band can have zero curvature at the origin.

        At w = -1/4 the coupling is sin(2t) sin²(t), so the slope vanishes
        despite a nonzero coupling away from zero. Check the gap and coupling
        within 1e-14 hartree and curvature within 3e-9 hartree bohr². The
        analytic reciprocal is undefined; never invert the stencil residual.
        """
        h: float = 2.0**-9
        full: BlockHoppingBandEvaluation
        weights: NDArray[np.float64]
        full, _, weights = self._stencil(d=1.0, amplitudes=(0.5, -0.25), h=h)
        energies: NDArray[np.float64] = full.band_energies.magnitude
        assert energies[2, 1] - energies[2, 0] == pytest.approx(
            expected=2.0, rel=0, abs=1.0e-14
        )
        assert full.bloch_evaluation.bloch_matrices[3].magnitude[0, 1] == pytest.approx(
            expected=math.sin(2 * h) * math.sin(h) ** 2, rel=0, abs=1.0e-14
        )
        # E_-(t) = -1 - 2t^6 + O(t^8): leading stencil error is 16h^4,
        # below 2.4e-10 hartree bohr² before binary64 cancellation.
        curvature: float = float(weights @ (energies[:, 0] - energies[2, 0]))
        assert curvature == pytest.approx(expected=0.0, rel=0, abs=3.0e-9)
