"""Numerically verify the first-neighbor diamond pp inverse in Chapter 21.

The observations are signed operator entries in fixed Cartesian p frames.
The two-channel inverse does not identify a model from band energies or
establish physical silicon parameters.
"""

from __future__ import annotations

import numpy as np
import pytest
from numpy.typing import NDArray
from projectkoios.physkit.solidstate.tb.bloch import (
    DenseBlockHoppingBlochEvaluation,
    DenseBlockHoppingBlochEvaluator,
)
from projectkoios.physkit.units import (
    ComplexMatrixQuantity,
    MatrixQuantity,
    PhysicalUnit,
    ScalarQuantity,
    UnitSystem,
)

from ksdft2effmass.hamiltonian import HermitianHamiltonian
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
    """Compare PhysKit cell and KSD full-center entries with tetrahedral bond sums."""

    @pytest.mark.parametrize(
        argnames=("pp_sigma_ev", "pp_pi_ev", "gamma_diagonal_ev", "x_yz_entry_ev"),
        argvalues=[
            pytest.param(3.0, 0.0, 4.0, 4.0, id="longitudinal-only"),
            pytest.param(0.0, 3.0, 8.0, -4.0, id="transverse-only"),
            pytest.param(-1.0, -1.0, -4.0, 0.0, id="isotropic"),
            pytest.param(3.0, -1.0, 4 / 3, 16 / 3, id="mixed-sign"),
            pytest.param(5.0, -2.0, 4 / 3, 28 / 3, id="same-gamma-distinct-x"),
        ],
    )
    def test__DiamondSp3sStarModel__hamiltonian_at__gamma_and_x_recover_pp_channels(
        self,
        *,
        pp_sigma_ev: float,
        pp_pi_ev: float,
        gamma_diagonal_ev: float,
        x_yz_entry_ev: float,
    ) -> None:
        """Recover both strengths after checking the directed block in both gauges.

        Parameters
        ----------
        pp_sigma_ev, pp_pi_ev : float
            Synthetic longitudinal and transverse bond energies in eV.
        gamma_diagonal_ev, x_yz_entry_ev : float
            Cell-gauge entries in eV from the four ideal diamond directions.
        """
        # Isolate the two first-shell pp slots in the ordered 15-parameter model.
        parameters_ev: NDArray[np.float64] = np.zeros(shape=15)
        parameters_ev[5:7] = pp_sigma_ev, pp_pi_ev
        model: DiamondSp3sStarModel = DiamondSp3sStarModel(
            geometry=DiamondSp3sStarGeometry(
                lattice_parameter=ScalarQuantity(
                    magnitude=4.0, unit=PhysicalUnit(expression="angstrom")
                )
            ),
            parameters=DiamondSp3sStarParameters.from_vector_ev(values=parameters_ev),
        )
        # The primitive columns have x components a/2, a/2, 0. Hence
        # A.T @ (2*pi/a, 0, 0) / (2*pi) = (1/2, 1/2, 0), not (1, 0, 0).
        fractional_points: NDArray[np.float64] = np.array(
            object=[[0.0] * 3, [0.5, 0.5, 0.0]]
        )
        cell_gauge: DenseBlockHoppingBlochEvaluation = (
            DenseBlockHoppingBlochEvaluator().evaluate(
                model=model.cell_gauge_model,
                fractional_wave_vectors=MatrixQuantity(
                    magnitude=fractional_points,
                    unit=UnitSystem.NONDIMENSIONAL.length_unit,
                ),
            )
        )
        # The intracell displacement adds +i at X; the reverse block gets -i.
        expected_x_block_ev: NDArray[np.float64] = np.array(
            object=[[0, 0, 0], [0, 0, x_yz_entry_ev], [0, x_yz_entry_ev, 0]]
        )
        for index, center_phase in ((0, 1.0), (1, 1j)):
            full_center: HermitianHamiltonian = model.hamiltonian_at(
                fractional_k=fractional_points[index]
            ).hamiltonian
            assert isinstance(full_center.matrix, ComplexMatrixQuantity)
            expected_cell_block_ev: NDArray[np.float64] = (
                gamma_diagonal_ev * np.eye(N=3) if index == 0 else expected_x_block_ev
            )
            # Absolute eV allowances cover binary64 sums, phases and inversion,
            # including the entries whose exact values vanish by symmetry.
            np.testing.assert_allclose(
                actual=np.stack(
                    arrays=(
                        cell_gauge.bloch_matrices[index].magnitude[1:4, 6:9],
                        full_center.matrix.magnitude[1:4, 6:9],
                        full_center.matrix.magnitude[6:9, 1:4],
                    )
                ),
                desired=np.stack(
                    arrays=(
                        expected_cell_block_ev,
                        center_phase * expected_cell_block_ev,
                        center_phase.conjugate() * expected_cell_block_ev,
                    )
                ),
                rtol=0.0,
                atol=1.0e-14,
            )
        # Chapter 21: g and x are signed cell-gauge entries in eV.
        g: complex = complex(cell_gauge.bloch_matrices[0].magnitude[1, 6])
        x: complex = complex(cell_gauge.bloch_matrices[1].magnitude[2, 8])
        np.testing.assert_allclose(
            actual=((g + 2 * x) / 4, (g - x) / 4),
            desired=(pp_sigma_ev, pp_pi_ev),
            rtol=0.0,
            atol=4.0e-15,
        )
