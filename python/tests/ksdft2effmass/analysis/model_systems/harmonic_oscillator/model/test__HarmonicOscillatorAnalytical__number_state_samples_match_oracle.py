"""Software verification of HarmonicOscillatorAnalytical.

Evidence profile: routine

Scope: sampled analytical number states and their energies.
"""

import numpy as np
import pytest

from ksdft2effmass.analysis.model_systems.harmonic_oscillator import (
    HarmonicOscillatorAnalytical,
    HarmonicOscillatorNondimensionalizer,
    Unitless,
    VectorQuantity,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = HarmonicOscillatorAnalytical


class TestHarmonicOscillatorAnalytical:
    """Own this HarmonicOscillatorAnalytical requirement."""

    @staticmethod
    def model() -> HarmonicOscillatorAnalytical:
        """Return the dimensionless exact oscillator model."""
        return HarmonicOscillatorAnalytical(
            HarmonicOscillatorNondimensionalizer().execute(
                hbar=1.0, mass=1.0, omega=1.0
            )
        )

    def test__HarmonicOscillatorAnalytical__number_state_samples_match_oracle(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-HO-010

        Requirement: The analytical model returns ordered exact energies and sampled
        normalized Hermite states as immutable binary64 arrays.

        Acceptance: For the dimensionless model, the first three energies are
        ``(0.5, 1.5, 2.5)`` and the ground state at zero is ``pi**(-1/4)``; returned
        arrays reject mutation.
        """
        model = self.model()
        energies = model.number_state_energies(3)
        states = model.number_state_wavefunctions(
            VectorQuantity(np.array([0.0]), Unitless()), 1
        )

        np.testing.assert_array_equal(energies.magnitude, np.array([0.5, 1.5, 2.5]))
        np.testing.assert_allclose(states.magnitude, np.array([[np.pi ** (-0.25)]]))
        assert isinstance(energies.unit, Unitless)
        assert isinstance(states.unit, Unitless)
        assert not energies.magnitude.flags.writeable
        assert not states.magnitude.flags.writeable
        with pytest.raises(ValueError, match="read-only"):
            energies.magnitude[0] = 1.0
