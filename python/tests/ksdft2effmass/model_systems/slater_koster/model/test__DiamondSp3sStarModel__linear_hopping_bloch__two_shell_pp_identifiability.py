"""Numerical verification of signed pp observations in two diamond shells (A3).

Use the KSD/PhysKit cell-gauge channels in fixed Cartesian frames. Onsite
energies and other channels are known zeros. The extra translated contrast
is a synthetic ambiguity, not a third shell of the production model. Neither
ordered eigenvalues nor fitted silicon parameters enter the inverse.
"""

from __future__ import annotations

import numpy as np
import pytest
from numpy.typing import NDArray
from projectkoios.physkit.solidstate.tb.slater_koster import (
    HomopolarSp3sStarLinearBlochEvaluation,
)
from projectkoios.physkit.units import (
    MatrixQuantity,
    PhysicalUnit,
    ScalarQuantity,
    UnitSystem,
)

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
    """Check which shell strengths the linear Bloch entries distinguish."""

    def _pp_channels(self) -> NDArray[np.complex128]:
        """Evaluate unit channels at Γ, X, generic G and withheld Q.

        Returns
        -------
        ndarray of complex128
            Fresh dimensionless array indexed by sample, source, target and
            channel. The last axis orders (σ₁, π₁, σ₂, π₂, translated contrast).
        """
        model: DiamondSp3sStarModel = DiamondSp3sStarModel(
            geometry=DiamondSp3sStarGeometry(
                lattice_parameter=ScalarQuantity(
                    magnitude=4.0, unit=PhysicalUnit(expression="angstrom")
                )
            ),
            parameters=DiamondSp3sStarParameters.from_vector_ev(
                values=np.zeros(shape=15)
            ),
        )
        points: NDArray[np.float64] = np.array(
            object=[[0.0] * 3, [0.5, 0.5, 0.0], [1 / 8, 1 / 4, 1 / 3], [1 / 4] * 3]
        )
        evaluation: HomopolarSp3sStarLinearBlochEvaluation = model.linear_hopping_bloch(
            fractional_wave_vectors=MatrixQuantity(
                magnitude=points, unit=UnitSystem.NONDIMENSIONAL.length_unit
            )
        )
        # PhysKit orders the groups by shell and puts ppσ, ppπ at slots 2, 3.
        channels: NDArray[np.complex128] = np.array(
            object=[
                [sample.magnitude for sample in group[channel]]
                for group in evaluation.bloch_matrices
                for channel in (2, 3)
            ]
        )
        # Translating half the first-shell contrast by each of ±2a₁ multiplies
        # its symbol by cos(4πq₁). This preserves the adjoint reverse and has
        # AB rather than AA support. It is not an FCC second neighbor.
        translated_contrast: NDArray[np.complex128] = np.cos(
            4 * np.pi * points[:, 0, None, None]
        ) * (2 * channels[0] - channels[1])
        return np.stack(arrays=(*channels, translated_contrast), axis=-1)

    def _observation_matrix(
        self, *, channels: NDArray[np.complex128]
    ) -> NDArray[np.float64]:
        """Select signed operator entries, without weighting or column scaling.

        Parameters
        ----------
        channels : ndarray of complex128
            Cell-gauge channel symbols produced for one test case.

        Returns
        -------
        ndarray of float64
            Six scalar observations for five possible unknowns (eV per eV).
            Q is deliberately absent. A and B denote the origin and quarter site.
        """
        return np.stack(
            arrays=(
                channels[0, 1, 6].real,  # Γ AB xx
                channels[0, 1, 1].real,  # Γ AA xx
                channels[1, 2, 8].real,  # X AB yz
                channels[1, 1, 1].real,  # X AA xx
                channels[2, 2, 8].imag,  # G AB yz, imaginary part
                channels[2, 1, 2].real,  # G AA xy
            )
        )

    def test__DiamondSp3sStarModel__linear_hopping_bloch__pp_shell_support(
        self,
    ) -> None:
        """Check all signed coefficients, including the forbidden sublattice blocks.

        Rank and condition alone cannot detect a sign flip. Use independent
        tetrahedral and FCC phase sums for the four physical columns and the
        translated control, allowing binary64 error in at most twelve terms.
        """
        # At G the four AB yz signs are (+, −, −, +). The two AA xy pairs
        # contribute cos(π/2) − cos(5π/12) to the σ coefficient.
        ab_yz: float = (1 + np.sqrt(2) / 2 - np.sqrt(3) / 2) / 3
        aa_xy: float = (np.sqrt(2) - np.sqrt(6)) / 4
        expected_coefficients: NDArray[np.float64] = np.array(
            object=[
                [4 / 3, 8 / 3, 0, 0, 0],
                [0, 0, 4, 8, 0],
                [4 / 3, -4 / 3, 0, 0, 4],
                [0, 0, -4, 0, 0],
                [ab_yz, -ab_yz, 0, 0, 0],
                [0, 0, aa_xy, -aa_xy, 0],
            ],
            dtype=np.float64,
        )
        np.testing.assert_allclose(
            actual=self._observation_matrix(channels=self._pp_channels()),
            desired=expected_coefficients,
            rtol=0.0,
            atol=1.0e-14,
        )

    @pytest.mark.parametrize(
        argnames=("rows", "unknown_count", "condition", "null_directions"),
        argvalues=[
            pytest.param((0, 1), 4, 3.0, ((2, -1, 0, 0), (0, 0, 2, -1)), id="gamma"),
            pytest.param((0, 1, 2, 3), 4, 5.269316246781410, (), id="gamma-x"),
            pytest.param((0, 1, 4, 5), 4, 25.76234219544309, (), id="gamma-generic"),
            pytest.param(
                (0, 1, 2, 3),
                5,
                3.121069384371563,
                ((2, -1, 0, 0, -1),),
                id="gamma-x-translated-alias",
            ),
            pytest.param(
                (0, 1, 2, 3, 4),
                5,
                26.68932403869009,
                (),
                id="generic-entry-resolves-alias",
            ),
        ],
    )
    def test__DiamondSp3sStarModel__linear_hopping_bloch__pp_observation_rank(
        self,
        *,
        rows: tuple[int, ...],
        unknown_count: int,
        condition: float,
        null_directions: tuple[tuple[int, ...], ...],
    ) -> None:
        """Compare rank, observable conditioning and the complete right kernel.

        Parameters
        ----------
        rows : tuple of int
            Scalar observations in the order defined above.
        unknown_count : int
            Four shell strengths, optionally followed by a fifth nuisance energy.
        condition : float
            Ratio of extreme nonzero singular values from the analytical rows
            in the silicon A3 control table, not an inverse on the kernel.
        null_directions : tuple of tuples of int
            Independent eV changes invisible to the selected observations.
        """
        observations: NDArray[np.float64] = self._observation_matrix(
            channels=self._pp_channels()
        )[list(rows), :unknown_count]
        # All nonzero analytical singular values exceed 0.34. The cutoff is
        # only a binary64 zero discriminator for these dimensionless matrices.
        singular_values: NDArray[np.float64] = np.linalg.svdvals(observations)
        rank: int = int(np.count_nonzero(a=singular_values > 1.0e-12))
        assert rank == unknown_count - len(null_directions)
        np.testing.assert_allclose(
            actual=singular_values[0] / singular_values[rank - 1],
            desired=condition,
            rtol=1.0e-13,
            atol=0.0,
        )
        if null_directions:
            shifts_ev: NDArray[np.float64] = np.array(
                object=null_directions, dtype=float
            )
            assert np.linalg.matrix_rank(A=shifts_ev, tol=1.0e-12) == len(
                null_directions
            )
            # Every row of shifts gives a distinct parameter vector with the
            # same observations as zero, up to roundoff in the bond sums.
            np.testing.assert_allclose(
                actual=observations @ shifts_ev.T, desired=0.0, rtol=0.0, atol=1.0e-14
            )

    def test__DiamondSp3sStarModel__linear_hopping_bloch__translated_pp_alias(
        self,
    ) -> None:
        """Exhibit distinct models agreeing on all Γ and X entries, but not at Q.

        The two synthetic inputs differ by a right-kernel vector. At Q the
        shift factor is −1 instead of +1, so the change doubles rather than
        cancels. This is an ambiguity of the extended family only.
        """
        channels: NDArray[np.complex128] = self._pp_channels()
        with_translation_ev: NDArray[np.float64] = np.array(
            object=[3.0, -1.0, 2.0, -2.0, 1.0]
        )
        without_translation_ev: NDArray[np.float64] = np.array(
            object=[5.0, -2.0, 2.0, -2.0, 0.0]
        )
        difference_ev: NDArray[np.complex128] = (
            channels @ with_translation_ev - channels @ without_translation_ev
        )
        # Compare the complete samples before selecting a distinguishing entry.
        np.testing.assert_allclose(
            actual=difference_ev[:2], desired=0.0, rtol=0.0, atol=2.0e-14
        )
        np.testing.assert_allclose(
            actual=difference_ev[3, 1, 7], desired=-2 - 2j, rtol=0.0, atol=2.0e-14
        )

    @pytest.mark.parametrize(
        argnames=("rows", "translated_ev"),
        argvalues=[
            pytest.param((0, 1, 2, 3), 0.0, id="gamma-x"),
            pytest.param((0, 1, 4, 5), 0.0, id="gamma-generic"),
            pytest.param((0, 1, 2, 3, 4), 1.0, id="resolved-translated-contrast"),
        ],
    )
    def test__DiamondSp3sStarModel__linear_hopping_bloch__predicts_withheld_pp_entries(
        self, *, rows: tuple[int, ...], translated_ev: float
    ) -> None:
        """Recover known strengths and predict the AB and AA xy entries at Q.

        Parameters
        ----------
        rows : tuple of int
            A square, injective selection; its size fixes the unknown count.
        translated_ev : float
            Synthetic translated-contrast strength in eV, zero when excluded.
        """
        channels: NDArray[np.complex128] = self._pp_channels()
        observations: NDArray[np.float64] = self._observation_matrix(channels=channels)
        # Independent sign sums for (3, -1, 2, -2) eV. At G the translated
        # term vanishes and cos(2π(q₁-q₃)) = cos(5π/12) on the xy FCC pair.
        samples_ev: NDArray[np.float64] = np.array(
            object=[
                4 / 3,
                -8,
                16 / 3 + 4 * translated_ev,
                -8,
                4 * (1 + np.sqrt(2) / 2 - np.sqrt(3) / 2) / 3,
                np.sqrt(2) - np.sqrt(6),
            ]
        )
        recovered_ev: NDArray[np.float64] = np.linalg.solve(
            a=observations[list(rows), : len(rows)], b=samples_ev[list(rows)]
        )
        # Absolute eV allowances cover binary64 phase sums and the small solve
        # (all three condition numbers are below 27 in the declared scaling).
        np.testing.assert_allclose(
            actual=recovered_ev,
            desired=(3, -1, 2, -2, translated_ev)[: len(rows)],
            rtol=0.0,
            atol=1.0e-13,
        )
        # At Q each negative primitive translation has phase -i and the
        # translated contrast changes sign. Keep both parts of the AB entry.
        np.testing.assert_allclose(
            actual=channels[3, 1, [7, 2], : len(rows)] @ recovered_ev,
            desired=((4 / 3 - translated_ev) * (1 + 1j), -4.0),
            rtol=0.0,
            atol=2.0e-13,
        )
