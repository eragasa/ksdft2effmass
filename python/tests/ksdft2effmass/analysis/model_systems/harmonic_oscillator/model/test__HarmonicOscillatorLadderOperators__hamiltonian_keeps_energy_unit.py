"""Software verification of HarmonicOscillatorLadderOperators.

Evidence profile: routine

Scope: hamiltonian keeps energy unit.
"""

import numpy as np
import pytest

from ksdft2effmass.analysis.model_systems.harmonic_oscillator import (
    HarmonicOscillatorAnalytical,
    HarmonicOscillatorLadderOperators,
    HarmonicOscillatorParameters,
    PhysicalUnit,
    ScalarQuantity,
    Unitless,
)
from ksdft2effmass.operators import LadderOperator1D

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = HarmonicOscillatorLadderOperators


class TestHarmonicOscillatorLadderOperators:
    """Own this HarmonicOscillatorLadderOperators requirement."""

    def test__HarmonicOscillatorLadderOperators__hamiltonian_keeps_energy_unit(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-HO-017

        Requirement: The retained ladder Hamiltonian carries the physical energy unit
        derived from compatible action and inverse-time parameters.

        Acceptance: ``hbar=2 J*s`` and ``omega=3/s`` produce diagonal energies
        ``(3, 9) J`` while ladder and number operators remain Unitless.
        """
        analytical = HarmonicOscillatorAnalytical(
            HarmonicOscillatorParameters(
                hbar=ScalarQuantity(2.0, PhysicalUnit("joule * second")),
                mass=ScalarQuantity(1.0, PhysicalUnit("kilogram")),
                omega=ScalarQuantity(3.0, PhysicalUnit("1 / second")),
            )
        )
        model = HarmonicOscillatorLadderOperators(analytical, LadderOperator1D(2))

        np.testing.assert_array_equal(
            model.hamiltonian().to_dense().magnitude, np.diag([3.0, 9.0])
        )
        assert model.hamiltonian().unit == PhysicalUnit("joule")
        assert isinstance(model.annihilation().unit, Unitless)
        assert isinstance(model.number().unit, Unitless)
