"""Synthetic inversion-sector numerical verification, not a silicon assignment."""

from dataclasses import FrozenInstanceError
from fractions import Fraction
from math import sqrt

import numpy as np
import pytest
from common_space.diagnostics.symmetry.diamond import (
    ComplexMatrix,
    DiamondSymmetryReconstruction,
)

pytestmark = [pytest.mark.integration, pytest.mark.numerical_verification]

_GAMMA = (Fraction(0), Fraction(0), Fraction(0))
# Inversion swaps each pair; the quarter translation has zero dot product.
_PAIRS = ((1, -1, 0), (-1, 1, 0), (0, 1, -1), (0, -1, 1))
# Small, well-conditioned binary64 controls; no CSD1 rank threshold is used.
_ROUNDOFF = 2e-14


class TestDiamondSymmetryReconstruction:
    """Distinguish sector multiplicity constraints from accidental orthogonality."""

    def _augmented_parent(self) -> tuple[ComplexMatrix, ComplexMatrix]:
        """Construct an analytic rank-one correction and its normalized parity frame.

        Returns
        -------
        tuple
            S = I + 3|even₁><even₁| and columns with signs (+,−,+,−).
            Only the first even column needs an extra normalization factor 1/2.
        """
        parity = np.array(
            [[1, 1, 0, 0], [1, -1, 0, 0], [0, 0, 1, 1], [0, 0, 1, -1]],
            dtype=np.complex128,
        ) / sqrt(2)
        metric = np.eye(4, dtype=np.complex128)
        metric[:2, :2] += 1.5
        parity[:, 0] /= 2
        return metric, parity

    @pytest.mark.parametrize(
        ("second_column", "expected_rank", "sector_ceiling"),
        [
            pytest.param(1, 2, 2, id="both-parities-aligned"),
            pytest.param(2, 1, 1, id="odd-sector-missing"),
            pytest.param(3, 1, 2, id="odd-sector-present-but-orthogonal"),
        ],
    )
    def test__DiamondSymmetryReconstruction__execute__sector_rank_ceiling(
        self, *, second_column: int, expected_rank: int, sector_ceiling: int
    ) -> None:
        """Compare a two-element group's rank ceiling with the actual raw overlap.

        Parameters
        ----------
        second_column, expected_rank, sector_ceiling
            Retained second parity vector, geometric overlap rank and the maximum
            permitted by matching even and odd dimensions, respectively.
        """
        metric, parent = self._augmented_parent()
        # Raw trials 2e₁, e₁+i e₂ have a nondiagonal Gram matrix. Inversion
        # takes column 2 to column 1 minus column 2, not to its own negative.
        trials = np.array([[2, 1], [0, 1j], [0, 0], [0, 0]], dtype=np.complex128)
        result = DiamondSymmetryReconstruction().execute(
            point=_GAMMA,
            miller_indices=_PAIRS,
            operation_index=0,
            overlap_metric=metric,
            parent_frame=parent,
            trial_coefficients=trials,
            retained_frame=np.eye(4, dtype=np.complex128)[:, [0, second_column]],
            residual_tolerance=_ROUNDOFF,
        )
        trial = np.array(result.trial_action)
        retained = np.array(result.retained_action)
        np.testing.assert_allclose(
            actual=result.parent_action,
            desired=np.diag([1, -1, 1, -1]),
            atol=_ROUNDOFF,
            rtol=0,
        )
        np.testing.assert_allclose(
            actual=trial, desired=[[1, 1], [0, -1]], atol=_ROUNDOFF, rtol=0
        )
        np.testing.assert_allclose(
            actual=retained,
            desired=np.diag([1, 1 if second_column == 2 else -1]),
            atol=_ROUNDOFF,
            rtol=0,
        )
        np.testing.assert_allclose(
            actual=result.raw_overlap,
            desired=np.array(
                [[2, 1], [0, 1j if second_column == 1 else 0j]], dtype=np.complex128
            ),
            atol=_ROUNDOFF,
            rtol=0,
        )
        gram = np.array([[4, 2], [2, 2]])
        np.testing.assert_allclose(
            actual=trial.conj().T @ gram @ trial, desired=gram, atol=_ROUNDOFF, rtol=0
        )
        # For inversion, P±=(I±D)/2. Raw trial projectors are orthogonal in
        # their Gram metric, not necessarily Hermitian in Euclidean coordinates.
        identity = np.eye(2)
        actions = np.stack((trial, retained))
        even, odd = (identity + actions) / 2, (identity - actions) / 2
        np.testing.assert_allclose(
            actual=actions @ actions,
            desired=np.stack((identity, identity)),
            atol=_ROUNDOFF,
            rtol=0,
        )
        np.testing.assert_allclose(
            actual=even @ even, desired=even, atol=_ROUNDOFF, rtol=0
        )
        np.testing.assert_allclose(
            actual=odd @ odd, desired=odd, atol=_ROUNDOFF, rtol=0
        )
        np.testing.assert_allclose(
            actual=even @ odd, desired=np.zeros_like(even), atol=_ROUNDOFF, rtol=0
        )
        np.testing.assert_allclose(
            actual=even + odd,
            desired=np.stack((identity, identity)),
            atol=_ROUNDOFF,
            rtol=0,
        )
        np.testing.assert_allclose(
            actual=even[0].conj().T @ gram @ odd[0],
            desired=np.zeros((2, 2)),
            atol=_ROUNDOFF,
            rtol=0,
        )
        # All nonzero singular values of these projectors and overlaps exceed 0.8.
        ceiling = sum(
            int(np.min(np.linalg.matrix_rank(projectors, tol=1e-12)))
            for projectors in (even, odd)
        )
        assert ceiling == sector_ceiling
        assert (
            np.linalg.matrix_rank(np.array(result.raw_overlap), tol=1e-12)
            == expected_rank
        )

    def test__DiamondSymmetryReconstruction__execute__identical_rank_nine_overlaps(
        self,
    ) -> None:
        """Two ten-column problems have equal raw overlaps but different inversion traces."""
        # Six inversion pairs form a synthetic twelve-state parent. Keep the
        # first nine parity vectors and vary the tenth: odd partner, new even
        # direction or new odd direction. No native wavefunction is involved.
        labels = tuple((s, -s, 0) for n in range(1, 7) for s in (n, -n))
        pair = np.array([[1, 1], [1, -1]], dtype=np.complex128) / sqrt(2)
        parent = np.kron(np.eye(6), pair).astype(np.complex128, copy=False)
        basis = np.eye(12, dtype=np.complex128)
        trials = basis[:, :10].copy()
        trials[0, 9] = 0.5j
        reconstruction = DiamondSymmetryReconstruction()
        results = [
            reconstruction.execute(
                point=_GAMMA,
                miller_indices=labels,
                operation_index=0,
                overlap_metric=basis,
                parent_frame=parent,
                trial_coefficients=trials,
                retained_frame=basis[:, [*range(9), last]],
                residual_tolerance=_ROUNDOFF,
            )
            for last in (9, 10, 11)
        ]
        overlaps = np.array([result.raw_overlap for result in results])
        np.testing.assert_array_equal(actual=overlaps[1], desired=overlaps[2])
        # Both replacement directions are exactly orthogonal to all ten trials.
        np.testing.assert_array_equal(
            actual=np.linalg.matrix_rank(overlaps, tol=1e-12), desired=[10, 9, 9]
        )
        # The inversion character is even multiplicity minus odd multiplicity.
        np.testing.assert_allclose(
            actual=np.array([np.trace(result.retained_action) for result in results]),
            desired=np.array([0, 2, 0]),
            atol=_ROUNDOFF,
            rtol=0,
        )

    def test__DiamondSymmetryReconstruction__execute__complex_parent_gauge(
        self,
    ) -> None:
        """Correlated complex changes of parent gauge preserve the two orbital actions."""
        metric, parent = self._augmented_parent()
        gauge = np.eye(4, dtype=np.complex128)
        gauge[:2, :2] = np.array([[1, 1j], [1j, 1]]) / sqrt(2)
        trials = gauge.conj().T[:, :2].copy()
        retained = trials[:, ::-1].copy()
        result = DiamondSymmetryReconstruction().execute(
            point=_GAMMA,
            miller_indices=_PAIRS,
            operation_index=0,
            overlap_metric=metric,
            parent_frame=parent @ gauge,
            trial_coefficients=trials,
            retained_frame=retained,
            residual_tolerance=_ROUNDOFF,
        )
        trials[:] = 0
        retained[:] = 0
        np.testing.assert_allclose(
            actual=result.parent_action,
            desired=np.array(
                [[0, 1j, 0, 0], [-1j, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, -1]],
                dtype=np.complex128,
            ),
            atol=_ROUNDOFF,
            rtol=0,
        )
        np.testing.assert_allclose(
            actual=result.trial_action, desired=np.diag([1, -1]), atol=_ROUNDOFF, rtol=0
        )
        np.testing.assert_allclose(
            actual=result.retained_action,
            desired=np.diag([-1, 1]),
            atol=_ROUNDOFF,
            rtol=0,
        )
        np.testing.assert_allclose(
            actual=result.raw_overlap, desired=[[0, 1], [1, 0]], atol=_ROUNDOFF, rtol=0
        )
        assert (
            type(result.raw_overlap) is tuple and type(result.raw_overlap[0]) is tuple
        )
        with pytest.raises(FrozenInstanceError):
            delattr(result, "raw_overlap")

    def test__DiamondSymmetryReconstruction__execute__complex_metric_phase(
        self,
    ) -> None:
        """Keep the signed inversion phase through a nondiagonal complex metric."""
        # On ±e₁, inversion maps e₁ to i times its partner. The even vector
        # v=(1,i)/√2 gives S=I+3vv† and S^(-1/2)=I−vv†/2, commuting with inversion.
        identity = np.eye(2, dtype=np.complex128)
        even = np.array([[1, -1j], [1j, 1]], dtype=np.complex128) / 2
        result = DiamondSymmetryReconstruction().execute(
            point=_GAMMA,
            miller_indices=((1, 0, 0), (-1, 0, 0)),
            operation_index=0,
            overlap_metric=identity + 3 * even,
            parent_frame=identity - even / 2,
            trial_coefficients=identity,
            retained_frame=identity,
            residual_tolerance=_ROUNDOFF,
        )
        expected = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
        np.testing.assert_allclose(
            actual=(result.parent_action, result.trial_action, result.retained_action),
            desired=np.stack((expected, expected, expected)),
            atol=_ROUNDOFF,
            rtol=0,
        )

    def test__DiamondSymmetryReconstruction__execute__distinct_radial_copies(
        self,
    ) -> None:
        """Two independent pairs of s-like copies exchange sites without radial mixing."""
        # Each pair is a distinct copy of the site permutation representation.
        # This tests coefficient multiplicity, not radial functions or a QE export.
        basis = np.eye(4, dtype=np.complex128)
        result = DiamondSymmetryReconstruction().execute(
            point=_GAMMA,
            miller_indices=_PAIRS,
            operation_index=0,
            overlap_metric=basis,
            parent_frame=basis,
            trial_coefficients=basis[:, [0, 2, 1, 3]],
            retained_frame=basis,
            residual_tolerance=_ROUNDOFF,
        )
        np.testing.assert_allclose(
            actual=result.trial_action,
            desired=basis[:, [2, 3, 0, 1]],
            atol=_ROUNDOFF,
            rtol=0,
        )
