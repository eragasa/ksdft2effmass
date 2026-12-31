"""Numerical verification of Γ-invisible pp shifts and cluster curvature (A4).

Only first-neighbor pp terms are nonzero. The three upper eigenvalues of
this synthetic diamond model coincide at Γ. Differentiate their mean, not
an arbitrary eigenvector or a purported silicon effective mass. Operator
terms below refer to the full-center gauge in fixed Cartesian p frames.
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
    """Contrast the operator derivatives and spectra of models with the same H(Γ)."""

    def _axial_stencil(
        self, *, shift_ev: float, step_inv_angstrom: float
    ) -> NDArray[np.complex128]:
        """Evaluate a Cartesian x stencil along the first Γ null direction of A3.

        Parameters
        ----------
        shift_ev : float
            Add (2δ, −δ) to the isotropic (1, 1) eV pair with δ = shift_ev.
        step_inv_angstrom : float
            Positive Cartesian wave-number step in inverse angstroms.

        Returns
        -------
        ndarray of complex128
            Three 10 by 10 full-center Hamiltonians in eV at −h, Γ and +h.
        """
        parameters_ev: NDArray[np.float64] = np.zeros(shape=15)
        parameters_ev[5:7] = 1 + 2 * shift_ev, 1 - shift_ev
        model: DiamondSp3sStarModel = DiamondSp3sStarModel(
            geometry=DiamondSp3sStarGeometry(
                lattice_parameter=ScalarQuantity(
                    magnitude=8.0, unit=PhysicalUnit(expression="angstrom")
                )
            ),
            parameters=DiamondSp3sStarParameters.from_vector_ev(values=parameters_ev),
        )
        # The primitive x projections are (a/2, a/2, 0) Å, not the bond
        # projection d = a/4 = 2 Å that enters the analytical full-center phase.
        fractional_step: NDArray[np.float64] = (
            step_inv_angstrom * np.array(object=[4.0, 4.0, 0.0]) / (2 * math.pi)
        )
        stencil_ev: NDArray[np.complex128] = np.empty(shape=(3, 10, 10), dtype=complex)
        for index, offset in enumerate((-1, 0, 1)):
            hamiltonian: HermitianHamiltonian = model.hamiltonian_at(
                fractional_k=offset * fractional_step
            ).hamiltonian
            assert isinstance(hamiltonian.matrix, ComplexMatrixQuantity)
            stencil_ev[index] = hamiltonian.matrix.magnitude
        return stencil_ev

    @pytest.mark.parametrize(
        argnames=("shift_ev", "slope_ev_angstrom", "interband_ev_angstrom2"),
        argvalues=[
            pytest.param(0.0, 0.0, 0.0, id="isotropic"),
            pytest.param(-1.0, -8.0, 32 / 3, id="negative-contrast"),
            pytest.param(1.0, 8.0, 32 / 3, id="positive-contrast"),
            pytest.param(2.0, 16.0, 128 / 3, id="interband-dominates"),
        ],
    )
    def test__DiamondSp3sStarModel__hamiltonian_at__gamma_interband_response(
        self,
        *,
        shift_ev: float,
        slope_ev_angstrom: float,
        interband_ev_angstrom2: float,
    ) -> None:
        """Separate the common direct term from the shift-dependent interband term.

        Parameters
        ----------
        shift_ev : float
            Strength of the Γ-invisible shift in eV.
        slope_ev_angstrom : float
            Signed imaginary yz slope of the forward pp block in eV Å.
        interband_ev_angstrom2 : float
            Mean interband contribution from the two transverse couplings,
            in eV Å². A sign reversal changes the slopes but not this term.
        """
        h: float = 1 / 64
        minus_ev, gamma_ev, plus_ev = self._axial_stencil(
            shift_ev=shift_ev, step_inv_angstrom=h
        )
        # Compare the entire matrix with one common target, not just its roots.
        expected_gamma_ev: NDArray[np.float64] = np.zeros(shape=(10, 10))
        expected_gamma_ev[1:4, 6:9] = expected_gamma_ev[6:9, 1:4] = 4 * np.eye(N=3)
        np.testing.assert_allclose(
            actual=gamma_ev, desired=expected_gamma_ev, rtol=0.0, atol=1.0e-14
        )
        # The ±4 eV p frames are (A ± B)/√2. The four uncoupled s and s*
        # coordinates have zero energy and no first derivative into the cluster.
        basis: NDArray[np.float64] = np.eye(N=10)
        upper: NDArray[np.float64] = (basis[:, 1:4] + basis[:, 6:9]) / math.sqrt(2)
        lower: NDArray[np.float64] = (basis[:, 1:4] - basis[:, 6:9]) / math.sqrt(2)
        interband_slope: NDArray[np.complex128] = (
            lower.T @ ((plus_ev - minus_ev) / (2 * h)) @ upper
        )
        # A centered first derivative multiplies the continuum slope by sinc(dh).
        phase: float = 2 * h
        slope_factor: float = math.sin(phase) / phase
        yz_exchange: NDArray[np.float64] = np.array(
            object=[[0.0, 0, 0], [0, 0, 1], [0, 1, 0]]
        )
        np.testing.assert_allclose(
            actual=interband_slope,
            desired=1j * slope_ev_angstrom * slope_factor * yz_exchange,
            rtol=0.0,
            atol=2.0e-14 / h,
        )
        # Divide both traces by three for the mean; the interband denominator
        # is +8 eV. These finite-step terms are not a spectral stencil sum.
        direct_ev_angstrom2: complex = complex(
            np.trace(a=upper.T @ (plus_ev - 2 * gamma_ev + minus_ev) @ upper)
        ) / (3 * h**2)
        mixing_ev_angstrom2: float = (
            2 * float(np.linalg.norm(x=interband_slope)) ** 2 / (3 * 8)
        )
        np.testing.assert_allclose(
            actual=direct_ev_angstrom2,
            desired=-16 * (math.sin(phase / 2) / (phase / 2)) ** 2,
            rtol=0.0,
            atol=4.0e-14 / h**2,
        )
        np.testing.assert_allclose(
            actual=mixing_ev_angstrom2,
            desired=interband_ev_angstrom2 * slope_factor**2,
            rtol=0.0,
            atol=1.0e-13 / h,
        )

    @pytest.mark.parametrize(
        argnames=("shift_ev", "transverse_factor", "curvature_ev_angstrom2"),
        argvalues=[
            pytest.param(0.0, -1.0, -16.0, id="isotropic"),
            pytest.param(-1.0, 0.0, -16 / 3, id="negative-contrast"),
            pytest.param(1.0, 0.0, -16 / 3, id="positive-contrast"),
            pytest.param(2.0, 3.0, 80 / 3, id="reversed-curvature"),
        ],
    )
    def test__DiamondSp3sStarModel__hamiltonian_at__upper_cluster_curvature(
        self,
        *,
        shift_ev: float,
        transverse_factor: float,
        curvature_ev_angstrom2: float,
    ) -> None:
        """Check the mean of the isolated triple against its axial singular values.

        Parameters
        ----------
        shift_ev : float
            Γ-invisible pp shift in eV.
        transverse_factor : float
            Dimensionless b in the repeated positive root 4√(1 + b sin²(dk)).
        curvature_ev_angstrom2 : float
            Continuum second derivative of the cluster mean in eV Å².
        """
        curvature_errors: list[float] = []
        for h in (1 / 64, 1 / 128):
            stencil_ev: NDArray[np.complex128] = self._axial_stencil(
                shift_ev=shift_ev, step_inv_angstrom=h
            )
            energies_ev: NDArray[np.float64] = np.linalg.eigvalsh(a=stencil_ev)
            # Throughout |k| ≤ 1/64 the lowest positive root is ≥ 4 cos(1/32)
            # and the next root is zero. No within-cluster tracking is needed.
            assert np.all(energies_ev[:, -3] - energies_ev[:, -4] > 3.99)
            mean_ev: NDArray[np.float64] = np.mean(a=energies_ev[:, -3:], axis=1)
            spectral_stencil: float = (
                float(mean_ev[2] - 2 * mean_ev[1] + mean_ev[0]) / h**2
            )
            # Rationalize the transverse root difference to avoid cancellation.
            phase: float = 2 * h
            b: float = transverse_factor
            increment: float = b * math.sin(phase) ** 2
            analytical_stencil: float = (
                8
                / (3 * h**2)
                * (
                    -2 * math.sin(phase / 2) ** 2
                    + 2 * increment / (1 + math.sqrt(1 + increment))
                )
            )
            # Binary64 phase sums and three eigenvalue means are divided by h².
            # This allowance is not part of the analytical O(h²) bias bound.
            roundoff: float = 1.0e-13 / h**2
            np.testing.assert_allclose(
                actual=spectral_stencil,
                desired=analytical_stencil,
                rtol=0.0,
                atol=roundoff,
            )
            bias_bound: float = 4 * 2**4 * h**2 / 3 * (1 / 12 + 2 * (abs(b) / 3 + b**2))
            error: float = abs(spectral_stencil - curvature_ev_angstrom2)
            assert error <= bias_bound + roundoff
            curvature_errors.append(error)
        # Halving the step should reduce this resolved leading quadratic error.
        assert curvature_errors[1] < curvature_errors[0] / 3
