"""Verify rejection of invalid synthetic symmetry inputs, not retained silicon data."""

from fractions import Fraction

import numpy as np
import pytest
from common_space.diagnostics.symmetry.diamond import (
    ComplexMatrix,
    DiamondSymmetryReconstruction,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]


class TestDiamondSymmetryReconstruction:
    """Test distinct preconditions of the independent metric restrictions."""

    def _check_inversion(
        self,
        *,
        metric: ComplexMatrix | None = None,
        parent: ComplexMatrix | None = None,
        trials: ComplexMatrix | None = None,
        retained: ComplexMatrix | None = None,
        tolerance: float = 1e-13,
    ) -> None:
        """Exercise an inversion exchanging rows 0 and 1 while fixing row 2.

        Parameters
        ----------
        metric, parent, trials, retained
            Overrides for an identity metric and parent with closed first pair.
        tolerance
            Synthetic Frobenius limit; the valid inputs have only phase roundoff.
        """
        basis = np.eye(3, dtype=np.complex128)
        DiamondSymmetryReconstruction().execute(
            point=(Fraction(0), Fraction(0), Fraction(0)),
            miller_indices=((1, 0, 0), (-1, 0, 0), (0, 0, 0)),
            operation_index=0,
            overlap_metric=basis if metric is None else metric,
            parent_frame=basis if parent is None else parent,
            trial_coefficients=basis[:, :2] if trials is None else trials,
            retained_frame=basis[:, :2] if retained is None else retained,
            residual_tolerance=tolerance,
        )

    @pytest.mark.parametrize(
        ("diagonal", "reason"),
        [
            pytest.param((1, -1, 1), "positive definite", id="negative"),
            pytest.param((1, 1, 0), "positive definite", id="singular"),
            pytest.param((1, 1, 1e-18), "positive definite", id="unresolved"),
            pytest.param((1, 2, 1), "metric covariance", id="unequal-pair"),
            pytest.param(
                (1e-20, 2e-20, 1e-20), "metric covariance", id="rescaled-unequal-pair"
            ),
            pytest.param(
                (2, 2, 1), "parent orthonormality", id="incorrect-parent-normalization"
            ),
        ],
    )
    def test__DiamondSymmetryReconstruction__execute__metric_preconditions(
        self, *, diagonal: tuple[float, float, float], reason: str
    ) -> None:
        """Distinguish metric positivity, covariance and parent normalization.

        Parameters
        ----------
        diagonal, reason
            Synthetic metric entries and first failed precondition.
        """
        with pytest.raises(ValueError, match=reason):
            self._check_inversion(metric=np.diag(diagonal).astype(np.complex128))

    def test__DiamondSymmetryReconstruction__execute__nonhermitian_metric(self) -> None:
        """Check both triangles before a Hermitian factorization can discard one."""
        metric = np.eye(3, dtype=np.complex128)
        metric[0, 1] = 1j
        with pytest.raises(ValueError, match="Hermitian"):
            self._check_inversion(metric=metric)

    @pytest.mark.parametrize(
        ("frame", "reason"),
        [
            pytest.param("parent", "parent leakage", id="truncated-parent"),
            pytest.param("trial", "trial leakage", id="noninvariant-trials"),
            pytest.param("retained", "retained leakage", id="noninvariant-retained"),
        ],
    )
    def test__DiamondSymmetryReconstruction__execute__ambient_leakage(
        self, *, frame: str, reason: str
    ) -> None:
        """Reject missing inversion partners even for a square projected map.

        Parameters
        ----------
        frame, reason
            Space missing the second row and its independent leakage diagnostic.
        """
        incomplete = np.eye(3, dtype=np.complex128)[:, [0, 2]]
        smaller = np.eye(2, dtype=np.complex128)
        with pytest.raises(ValueError, match=reason):
            if frame == "parent":
                self._check_inversion(
                    parent=incomplete, trials=smaller, retained=smaller
                )
            elif frame == "trial":
                self._check_inversion(trials=incomplete)
            else:
                self._check_inversion(retained=incomplete)

    @pytest.mark.parametrize(
        ("trials", "reason"),
        [
            pytest.param(
                np.eye(3, dtype=np.complex128)[:, [0, 0]], "independent", id="dependent"
            ),
            pytest.param(
                np.eye(3, dtype=np.complex128)[:, :2] * [1, 1e-18],
                "independent",
                id="ill-conditioned",
            ),
            pytest.param(
                np.eye(2, dtype=np.complex128), "dimensions", id="missing-band"
            ),
            pytest.param(np.ones(3, dtype=np.complex128), "matrices", id="vector"),
            pytest.param(
                np.empty((3, 0), dtype=np.complex128), "nonempty", id="no-trials"
            ),
            pytest.param(
                np.full((3, 2), np.nan, dtype=np.complex128), "finite", id="nan"
            ),
            pytest.param(
                np.full((3, 2), np.inf, dtype=np.complex128), "finite", id="infinite"
            ),
        ],
    )
    def test__DiamondSymmetryReconstruction__execute__unusable_trials(
        self, *, trials: ComplexMatrix, reason: str
    ) -> None:
        """Reject unusable raw columns without completion or regularization.

        Parameters
        ----------
        trials, reason
            Malformed trial array and its expected failure.
        """
        with pytest.raises(ValueError, match=reason):
            self._check_inversion(trials=trials)

    def test__DiamondSymmetryReconstruction__execute__retained_normalization(
        self,
    ) -> None:
        """Do not normalize a scaled retained frame to make it eligible."""
        with pytest.raises(ValueError, match="retained orthonormality"):
            self._check_inversion(retained=2 * np.eye(3, dtype=np.complex128)[:, :2])

    @pytest.mark.parametrize(
        "tolerance",
        [0.0, -1.0, 1.0, np.inf, np.nan],
        ids=["zero", "negative", "unit", "infinite", "nan"],
    )
    def test__DiamondSymmetryReconstruction__execute__invalid_limit(
        self, *, tolerance: float
    ) -> None:
        """Reject a nonfinite or out-of-domain diagnostic limit.

        Parameters
        ----------
        tolerance
            Invalid absolute limit for the dimensionless checks.
        """
        with pytest.raises(ValueError, match="tolerance"):
            self._check_inversion(tolerance=tolerance)

    @pytest.mark.parametrize(
        "tolerance", [True, "1e-12"], ids=["boolean", "numeric-string"]
    )
    def test__DiamondSymmetryReconstruction__execute__limit_type(
        self, *, tolerance: float
    ) -> None:
        """Reject implicit scalar conversions at the runtime boundary.

        Parameters
        ----------
        tolerance
            Non-float value supplied by pytest.
        """
        with pytest.raises(TypeError, match="built-in float"):
            self._check_inversion(tolerance=tolerance)

    @pytest.mark.parametrize(
        "trials",
        [
            np.ones((3, 2), dtype=bool),
            np.full((3, 2), "1"),
            np.eye(3, dtype=np.complex64),
        ],
        ids=["boolean", "numeric-string", "single-precision"],
    )
    def test__DiamondSymmetryReconstruction__execute__coefficient_type(
        self, *, trials: ComplexMatrix
    ) -> None:
        """Reject foreign coefficient types without converting their values.

        Parameters
        ----------
        trials
            Non-complex128 array supplied by pytest.
        """
        with pytest.raises(TypeError, match="complex128"):
            self._check_inversion(trials=trials)
