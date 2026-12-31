"""Synthetic group-law verification for diamond actions, not silicon band evidence."""

from fractions import Fraction
from itertools import permutations, product

import numpy as np
import pytest
from common_space.diagnostics.symmetry.diamond import (
    DiamondSymmetryReconstruction,
    FractionalPoint,
)

pytestmark = [pytest.mark.integration, pytest.mark.numerical_verification]


class TestDiamondSymmetryReconstruction:
    """Check ordered products against the Cartesian signed-permutation group."""

    @pytest.mark.parametrize(
        ("point", "indices"),
        [
            pytest.param(
                (Fraction(0), Fraction(0), Fraction(0)), tuple(range(48)), id="gamma"
            ),
            pytest.param(
                (Fraction(0), Fraction(1, 3), Fraction(0)),
                (7, 12, 23, 28, 34, 42),
                id="third-axis",
            ),
        ],
    )
    def test__DiamondSymmetryReconstruction__execute__ordered_products(
        self, *, point: FractionalPoint, indices: tuple[int, ...]
    ) -> None:
        """Check every product, including noncommuting rotations, in raw trial coordinates.

        Parameters
        ----------
        point, indices
            Ideal points and geometric stabilizers with trivial translation factor
            systems: lattice translations have phase one at Γ, and all six chosen
            representatives at the second point have zero translation.
        """
        basis = np.eye(8, dtype=np.complex128)
        # Use both signs of the first shell and shear one trial to test the
        # nonorthogonal representation rather than just signed permutations.
        shell = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1))
        labels = shell + tuple((-x, -y, -z) for x, y, z in shell)
        trials = basis.copy()
        trials[0, 1] = 0.5j
        orbitals = DiamondSymmetryReconstruction()
        actions = np.array(
            [
                orbitals.execute(
                    point=point,
                    miller_indices=labels,
                    operation_index=index,
                    overlap_metric=basis,
                    parent_frame=basis,
                    trial_coefficients=trials,
                    retained_frame=basis,
                    residual_tolerance=2e-14,
                ).trial_action
                for index in indices
            ]
        )
        # Build the multiplication table on Cartesian axes, not from the
        # reconstructed coefficients or the production reciprocal rotations.
        cartesian = [
            np.diag(signs) @ np.eye(3, dtype=int)[list(axes)]
            for axes in permutations(range(3))
            for signs in product((-1, 1), repeat=3)
        ]
        rotations = [cartesian[index] for index in indices]
        order = {tuple(r.flat): i for i, r in enumerate(rotations)}
        products = np.array(
            [[order[tuple((a @ b).flat)] for b in rotations] for a in rotations]
        )
        # Binary64 quarter-turn phases and short, well-conditioned frame products.
        np.testing.assert_allclose(
            actual=actions[:, None] @ actions[None, :],
            desired=actions[products],
            atol=2e-14,
            rtol=0,
        )
