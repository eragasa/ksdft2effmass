"""Numerically verify eight-plus-two elimination in a synthetic sp3s* model.

Use KSD/PhysKit and NumPy linear solves to check the Chapter 21 Schur identity.
This assigns no physical character to silicon's extra trial coordinates.
"""

from __future__ import annotations

import math

import numpy as np
import pytest
from numpy.typing import NDArray
from projectkoios.physkit.units import (
    ComplexMatrixQuantity,
    PhysicalUnit,
    ScalarQuantity,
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
    """Compare compression with elimination in a solvable diamond X matrix."""

    def _partitioned_x_point_hamiltonian(
        self, *, coupled_auxiliary_count: int
    ) -> tuple[NDArray[np.complex128], NDArray[np.complex128], NDArray[np.complex128]]:
        """Partition the full-center X Hamiltonian for a single synthetic case.

        Parameters
        ----------
        coupled_auxiliary_count : int
            Keep the first zero, one or two coupling columns in site order.
            Keeping only one breaks site equivalence in this control.

        Returns
        -------
        tuple of complex128 arrays
            Retained (8 by 8), coupling (8 by 2) and auxiliary (2 by 2) blocks
            in eV. The lower coupling block is the adjoint of the upper one.
        """
        # At X the s*--p_x amplitude has magnitude (4/sqrt(3)) V = 2 eV.
        # All retained onsite energies vanish; both s* energies are 3 eV.
        parameters_ev: NDArray[np.float64] = np.zeros(shape=15)
        parameters_ev[2], parameters_ev[7] = 3.0, math.sqrt(3.0) / 2
        model: DiamondSp3sStarModel = DiamondSp3sStarModel(
            geometry=DiamondSp3sStarGeometry(
                lattice_parameter=ScalarQuantity(
                    magnitude=4.0, unit=PhysicalUnit(expression="angstrom")
                )
            ),
            parameters=DiamondSp3sStarParameters.from_vector_ev(values=parameters_ev),
        )
        x_hamiltonian: HermitianHamiltonian = model.hamiltonian_at(
            fractional_k=np.array(object=[0.5, 0.5, 0.0])
        ).hamiltonian
        assert isinstance(x_hamiltonian.matrix, ComplexMatrixQuantity)
        # Move the second s coordinate at each site to the final two slots.
        orbital_order: tuple[int, ...] = (0, 1, 2, 3, 5, 6, 7, 8, 4, 9)
        reordered_ev: NDArray[np.complex128] = x_hamiltonian.matrix.magnitude[
            np.ix_(orbital_order, orbital_order)
        ]
        coupling_ev: NDArray[np.complex128] = reordered_ev[:8, 8:].copy()
        coupling_ev[:, coupled_auxiliary_count:] = 0.0
        return reordered_ev[:8, :8], coupling_ev, reordered_ev[8:, 8:]

    @pytest.mark.parametrize(
        argnames="coupled_auxiliary_count",
        argvalues=[
            pytest.param(0, id="uncoupled"),
            pytest.param(1, id="origin-auxiliary-only"),
            pytest.param(2, id="both-sites-coupled"),
        ],
    )
    @pytest.mark.parametrize(
        argnames="energy_ev",
        argvalues=[
            pytest.param(1.0, id="below-pole"),
            pytest.param(5.0, id="above-pole"),
        ],
    )
    def test__DiamondSp3sStarModel__hamiltonian_at__schur_term_targets_opposite_px(
        self, *, coupled_auxiliary_count: int, energy_ev: float
    ) -> None:
        """Compare the signed correction with the independent one-channel formula.

        Parameters
        ----------
        coupled_auxiliary_count : int
            Number of active columns. They are independent in this fixture
            because they couple to distinct retained orbitals.
        energy_ev : float
            Real energy in eV away from the shared 3 eV auxiliary level.
        """
        retained_ev, coupling_ev, auxiliary_ev = self._partitioned_x_point_hamiltonian(
            coupled_auxiliary_count=coupled_auxiliary_count
        )
        correction_ev: NDArray[np.complex128] = coupling_ev @ np.linalg.solve(
            a=energy_ev * np.eye(N=2) - auxiliary_ev, b=coupling_ev.conj().T
        )
        # Each s* couples only to the other site's p_x (indices 5 and 1).
        expected_diagonal_ev: NDArray[np.float64] = np.zeros(shape=8)
        expected_diagonal_ev[[5, 1][:coupled_auxiliary_count]] = 4.0 / (energy_ev - 3.0)
        np.testing.assert_array_equal(
            actual=retained_ev, desired=np.zeros(shape=(8, 8))
        )
        np.testing.assert_allclose(
            actual=correction_ev,
            desired=np.diag(v=expected_diagonal_ev),
            rtol=0.0,
            atol=8.0e-15,
        )
        # Nonzero singular values are 2 eV, far above the phase roundoff floor.
        assert (
            np.linalg.matrix_rank(A=correction_ev, tol=1.0e-13)
            == coupled_auxiliary_count
        )

    def test__DiamondSp3sStarModel__hamiltonian_at__elimination_preserves_eigenpairs(
        self,
    ) -> None:
        """Check that elimination, unlike compression, preserves both roots of E(E-3)=4.

        The two coupled pairs give repeated roots. Test the residual of each
        retained vector rather than a particular orientation within its eigenspace.
        """
        retained_ev, coupling_ev, auxiliary_ev = self._partitioned_x_point_hamiltonian(
            coupled_auxiliary_count=2
        )
        energies_ev, eigenvectors = np.linalg.eigh(
            a=np.block(
                arrays=[
                    [retained_ev, coupling_ev],
                    [coupling_ev.conj().T, auxiliary_ev],
                ]
            )
        )
        coupled_eigenstate_indices: list[int] = [0, 1, 8, 9]
        np.testing.assert_allclose(
            actual=energies_ev[coupled_eigenstate_indices],
            desired=(-1.0, -1.0, 4.0, 4.0),
            rtol=0.0,
            atol=1.0e-14,
        )
        for index in coupled_eigenstate_indices:
            energy_ev: float = float(energies_ev[index])
            retained_vector: NDArray[np.complex128] = eigenvectors[:8, index]
            compression_residual: NDArray[np.complex128] = (
                retained_ev @ retained_vector - energy_ev * retained_vector
            )
            # The smaller exact compression residual norm is 2/sqrt(5) eV.
            assert np.linalg.norm(x=compression_residual) > 0.5
            eliminated_sector_contribution: NDArray[np.complex128] = (
                coupling_ev
                @ np.linalg.solve(
                    a=energy_ev * np.eye(N=2) - auxiliary_ev,
                    b=coupling_ev.conj().T @ retained_vector,
                )
            )
            # Allow for the binary64 eigensolve and the subsequent linear solve.
            np.testing.assert_allclose(
                actual=eliminated_sector_contribution,
                desired=-compression_residual,
                rtol=0.0,
                atol=5.0e-14,
            )

    def test__DiamondSp3sStarModel__hamiltonian_at__singular_auxiliary_resolvent(
        self,
    ) -> None:
        """Require the solve at exactly 3 eV to fail; no pseudoinverse is allowed."""
        _, coupling_ev, auxiliary_ev = self._partitioned_x_point_hamiltonian(
            coupled_auxiliary_count=2
        )
        with pytest.raises(
            expected_exception=np.linalg.LinAlgError, match="Singular matrix"
        ):
            np.linalg.solve(a=3.0 * np.eye(N=2) - auxiliary_ev, b=coupling_ev.conj().T)
