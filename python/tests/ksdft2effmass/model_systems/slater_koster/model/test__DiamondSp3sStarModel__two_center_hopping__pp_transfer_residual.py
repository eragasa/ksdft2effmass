"""Numerically verify the two-center hopping transfer residual in Chapter 21.

The dimer prediction and bulk block are synthetic, in compatible real Cartesian
p frames. This tests the error decomposition, not transferability in silicon.
"""

from __future__ import annotations

import numpy as np
import pytest
from numpy.typing import NDArray
from projectkoios.physkit.units import PhysicalUnit, ScalarQuantity

from ksdft2effmass.model_systems.slater_koster import (
    DiamondSp3sStarGeometry,
    DiamondSp3sStarModel,
    DiamondSp3sStarParameters,
)

pytestmark: list[pytest.MarkDecorator] = [
    pytest.mark.integration,
    pytest.mark.numerical_verification,
]


class TestDiamondSp3sStarModel:
    """Compare KSD two-center predictions with an independently specified bond."""

    def _first_neighbor_pp_model(
        self, *, pp_sigma_ev: float, pp_pi_ev: float
    ) -> DiamondSp3sStarModel:
        """Build a fresh model for either the prediction or the projection.

        Parameters
        ----------
        pp_sigma_ev, pp_pi_ev : float
            Longitudinal and transverse bond strengths in eV.

        Returns
        -------
        DiamondSp3sStarModel
            Synthetic cell with all other interaction and onsite energies zero.
        """
        parameters_ev: NDArray[np.float64] = np.zeros(shape=15)
        parameters_ev[5:7] = pp_sigma_ev, pp_pi_ev
        return DiamondSp3sStarModel(
            geometry=DiamondSp3sStarGeometry(
                lattice_parameter=ScalarQuantity(
                    magnitude=4.0, unit=PhysicalUnit(expression="angstrom")
                )
            ),
            parameters=DiamondSp3sStarParameters.from_vector_ev(values=parameters_ev),
        )

    @pytest.mark.parametrize(
        argnames=("rotate_orbital_frame", "reverse_bond"),
        argvalues=[
            pytest.param(False, False, id="axial"),
            pytest.param(True, False, id="rotated"),
            pytest.param(True, True, id="rotated-reverse"),
        ],
    )
    def test__DiamondSp3sStarModel__two_center_hopping__separates_pp_transfer_errors(
        self, *, rotate_orbital_frame: bool, reverse_bond: bool
    ) -> None:
        """Check the signed remainder and squared errors against the axial block.

        Parameters
        ----------
        rotate_orbital_frame : bool
            Apply the same proper rotation to the bond and both site frames.
        reverse_bond : bool
            Transpose the directed block and reverse its unit vector.
        """
        rotation: NDArray[np.float64] = np.eye(N=3)
        if rotate_orbital_frame:
            rotation = np.array(object=[[1, -2, 2], [2, 2, 1], [-2, 1, 2]]) / 3
        bond_direction: NDArray[np.float64] = rotation[:, 0]
        # The axial longitudinal entry is 4 and the transverse mean is -1.
        # The traceless split and skew pair lie outside the two-center form.
        axial_block_ev: NDArray[np.float64] = np.array(
            object=[[4.0, 0.5, 0], [-0.5, 0, 0], [0, 0, -2]]
        )
        synthetic_bulk_hopping_block: NDArray[np.float64] = (
            rotation @ axial_block_ev @ rotation.T
        )
        if reverse_bond:
            bond_direction = -bond_direction
            synthetic_bulk_hopping_block = synthetic_bulk_hopping_block.T
        dimer_hopping_block: NDArray[np.float64] = self._first_neighbor_pp_model(
            pp_sigma_ev=3.0, pp_pi_ev=-2.0
        ).two_center_hopping(shell=1, direction_cosines=bond_direction)[1:4, 1:4]
        projected_sigma_ev: float = float(
            bond_direction @ synthetic_bulk_hopping_block @ bond_direction
        )
        projected_pi_ev: float = (
            float(np.trace(a=synthetic_bulk_hopping_block)) - projected_sigma_ev
        ) / 2
        projected_two_center_block: NDArray[np.float64] = self._first_neighbor_pp_model(
            pp_sigma_ev=projected_sigma_ev, pp_pi_ev=projected_pi_ev
        ).two_center_hopping(shell=1, direction_cosines=bond_direction)[1:4, 1:4]
        # Rotate back: the norm alone cannot distinguish reversal. Absolute
        # tolerances allow binary64 roundoff in the rotations and squared sums.
        remainder_ev: NDArray[np.float64] = (
            synthetic_bulk_hopping_block - projected_two_center_block
        )
        skew_ev: float = -0.5 if reverse_bond else 0.5
        np.testing.assert_allclose(
            actual=rotation.T @ remainder_ev @ rotation,
            desired=[[0.0, skew_ev, 0.0], [-skew_ev, 1.0, 0.0], [0.0, 0.0, -1.0]],
            rtol=0.0,
            atol=4.0e-15,
        )
        # In eV²: unremovable 1² + (-1)² + 2(1/2)² = 5/2;
        # the errors in the two strengths cost 1² + 2(1²) = 3.
        np.testing.assert_allclose(
            actual=(
                projected_sigma_ev,
                projected_pi_ev,
                np.sum(a=remainder_ev**2),
                np.sum(a=(projected_two_center_block - dimer_hopping_block) ** 2),
                np.sum(a=(synthetic_bulk_hopping_block - dimer_hopping_block) ** 2),
            ),
            desired=(4.0, -1.0, 2.5, 3.0, 5.5),
            rtol=0.0,
            atol=2.0e-14,
        )
