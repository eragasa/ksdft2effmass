"""Software verification of HarmonicOscillatorLadderOperators.

Evidence profile: routine

Scope: hamiltonian keeps ladder contract.
"""

import numpy as np
import pytest

from ksdft2effmass.analysis.model_systems.harmonic_oscillator import (
    HarmonicOscillatorAnalytical,
    HarmonicOscillatorLadderOperators,
    HarmonicOscillatorNondimensionalizer,
    Unitless,
)
from ksdft2effmass.operators import LadderOperator1D

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = HarmonicOscillatorLadderOperators


class TestHarmonicOscillatorLadderOperators:
    """Own this HarmonicOscillatorLadderOperators requirement."""

    @staticmethod
    def model() -> HarmonicOscillatorLadderOperators:
        """Return a three-state dimensionless retained ladder model."""
        analytical = HarmonicOscillatorAnalytical(
            HarmonicOscillatorNondimensionalizer().execute(
                hbar=1.0, mass=1.0, omega=1.0
            )
        )
        return HarmonicOscillatorLadderOperators(analytical, LadderOperator1D(3))

    def test__HarmonicOscillatorLadderOperators__hamiltonian_keeps_ladder_contract(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-HO-014

        Requirement: The oscillator-specific model composes a generic retained
        ladder basis and applies the analytical oscillator energy scale.

        Acceptance: In the dimensionless three-state basis, ``H`` is exactly
        ``diag(0.5,1.5,2.5)``, retains Unitless, and is immutable.
        """
        model = self.model()

        np.testing.assert_array_equal(
            model.hamiltonian().to_dense().magnitude, np.diag([0.5, 1.5, 2.5])
        )
        assert isinstance(model.hamiltonian().unit, Unitless)
        assert not model.hamiltonian().data.flags.writeable
