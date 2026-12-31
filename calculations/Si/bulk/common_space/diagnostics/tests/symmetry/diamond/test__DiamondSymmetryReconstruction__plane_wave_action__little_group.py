"""Numerically verify synthetic diamond plane waves, not QE symmetries."""

from fractions import Fraction
from itertools import permutations, product
from math import prod, sqrt

import numpy as np
import pytest
from common_space.diagnostics.symmetry.diamond import (
    DiamondSymmetryReconstruction,
    FractionalPoint,
    MillerIndex,
)

pytestmark = [pytest.mark.integration, pytest.mark.numerical_verification]

_GAMMA = (Fraction(0), Fraction(0), Fraction(0))
_THIRD = (Fraction(0), Fraction(1, 3), Fraction(0))


class TestDiamondSymmetryReconstruction:
    """Test the inventory's operation order against a Cartesian shell oracle."""

    @pytest.mark.parametrize(
        ("point", "operations"),
        [
            pytest.param(_GAMMA, tuple(range(48)), id="gamma-cubic"),
            pytest.param(_THIRD, (7, 12, 23, 28, 34, 42), id="third-axis-stabilizer"),
        ],
    )
    def test__DiamondSymmetryReconstruction__plane_wave_action__cartesian_shell(
        self, *, point: FractionalPoint, operations: tuple[int, ...]
    ) -> None:
        """Check every target and phase for the eight Cartesian cube corners.

        Parameters
        ----------
        point, operations
            Exact synthetic point and the expected geometric stabilizer IDs.
        """
        # In reciprocal units 2π/a the first shell consists of (±1,±1,±1).
        # Dotting with the three primitive direct vectors gives the Miller labels.
        corners = tuple(product((-1, 1), repeat=3))
        labels = tuple(
            ((x + z) // 2, (x + y) // 2, (y + z) // 2) for x, y, z in corners
        )
        rotations = tuple(product(permutations(range(3)), corners))
        expected: list[tuple[int, complex]] = []
        actual: list[tuple[int, complex]] = []
        reconstruction = DiamondSymmetryReconstruction()
        for index in operations:
            axes, signs = rotations[index]
            # An odd number of sign flips exchanges sites, hence t=a(1,1,1)/4.
            # Only Γ has such operations in these two stabilizers.
            for corner in corners:
                x, y, z = (
                    corner[axis] * sign for axis, sign in zip(axes, signs, strict=True)
                )
                phase = (-1j) ** ((x + y + z) % 4) if prod(signs) == -1 else 1 + 0j
                expected.append((corners.index((x, y, z)), phase))
            actual.extend(
                reconstruction.plane_wave_action(
                    point=point, miller_indices=labels, operation_index=index
                )
            )
        # Integer target differences are at least one; allow only phase roundoff.
        np.testing.assert_allclose(actual=actual, desired=expected, atol=4e-16, rtol=0)

    def test__DiamondSymmetryReconstruction__plane_wave_action__inversion_wrap(
        self,
    ) -> None:
        """Inversion at half a reciprocal vector exchanges 0 and −e₁ with signed eighth turns."""
        action = DiamondSymmetryReconstruction().plane_wave_action(
            point=(Fraction(1, 2), Fraction(0), Fraction(0)),
            miller_indices=((0, 0, 0), (-1, 0, 0)),
            operation_index=0,
        )
        np.testing.assert_allclose(
            actual=action,
            desired=((1, (1 + 1j) / sqrt(2)), (0, (1 - 1j) / sqrt(2))),
            atol=5e-16,
            rtol=0,
        )

    @pytest.mark.parametrize(
        ("point", "support", "index", "reason"),
        [
            pytest.param(
                _THIRD, ((0, 0, 0),), 0, "does not stabilize", id="different-fiber"
            ),
            pytest.param(_GAMMA, ((1, 0, 0),), 0, "not closed", id="missing-negative"),
            pytest.param(_GAMMA, ((0, 0, 0),) * 2, 7, "unique", id="duplicate-label"),
            pytest.param(_GAMMA, (), 7, "nonempty", id="empty-support"),
            pytest.param(_GAMMA, ((0, 0, 0),), -1, "unknown", id="negative-index"),
            pytest.param(_GAMMA, ((0, 0, 0),), 48, "unknown", id="past-end"),
        ],
    )
    def test__DiamondSymmetryReconstruction__plane_wave_action__invalid_domain(
        self,
        *,
        point: FractionalPoint,
        support: tuple[MillerIndex, ...],
        index: int,
        reason: str,
    ) -> None:
        """Reject unsupported domains rather than dropping rows or snapping k.

        Parameters
        ----------
        point, support, index, reason
            Synthetic geometry, operation and expected domain failure.
        """
        with pytest.raises(ValueError, match=reason):
            DiamondSymmetryReconstruction().plane_wave_action(
                point=point, miller_indices=support, operation_index=index
            )

    @pytest.mark.parametrize(
        ("point", "support", "index", "reason"),
        [
            pytest.param(
                (0.0, 0.0, 0.0), ((0, 0, 0),), 7, "Fractions", id="floating-point"
            ),
            pytest.param(
                _GAMMA, ((False, 0, 0),), 7, "Miller", id="boolean-coordinate"
            ),
            pytest.param(_GAMMA, ((0, 0, 0),), True, "integer", id="boolean-index"),
            pytest.param(_GAMMA, ((0, 0, 0),), "7", "integer", id="text-index"),
        ],
    )
    def test__DiamondSymmetryReconstruction__plane_wave_action__exact_scalars(
        self,
        *,
        point: FractionalPoint,
        support: tuple[MillerIndex, ...],
        index: int,
        reason: str,
    ) -> None:
        """Reject lookalike values injected through pytest's runtime boundary.

        Parameters
        ----------
        point, support, index, reason
            One malformed numeric input and its expected diagnostic.
        """
        with pytest.raises(TypeError, match=reason):
            DiamondSymmetryReconstruction().plane_wave_action(
                point=point, miller_indices=support, operation_index=index
            )
