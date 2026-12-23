"""Software verification of HarmonicOscillatorAnalytical.

Evidence profile: routine

Scope: number state energies keep unit.
"""

import numpy as np
import pytest

from ksdft2effmass.analysis.model_systems.harmonic_oscillator import (
    HarmonicOscillatorAnalytical,
    HarmonicOscillatorParameters,
    PhysicalUnit,
    ScalarQuantity,
    Unitless,
    VectorQuantity,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = HarmonicOscillatorAnalytical


class TestHarmonicOscillatorAnalytical:
    """Own this HarmonicOscillatorAnalytical requirement."""

    def test__HarmonicOscillatorAnalytical__number_state_energies_keep_unit(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-HO-015

        Requirement: The analytical model converts compatible physical parameter
        units to its canonical energy and wavefunction units.

        Acceptance: ``hbar=1 J*s``, ``m=1 kg``, and ``omega=1/s`` produce ground
        energy ``0.5 J`` and a coordinate-space wavefunction in ``m**-0.5``.
        """
        model = HarmonicOscillatorAnalytical(
            HarmonicOscillatorParameters(
                hbar=ScalarQuantity(1.0, PhysicalUnit("joule * second")),
                mass=ScalarQuantity(1.0, PhysicalUnit("kilogram")),
                omega=ScalarQuantity(1.0, PhysicalUnit("1 / second")),
            )
        )

        assert model.number_state_energies(1).unit == PhysicalUnit("joule")
        assert model.number_state_energies(1).magnitude[0] == 0.5
        assert model.number_state_wavefunctions(
            VectorQuantity(np.array([0.0]), Unitless()), 1
        ).unit == PhysicalUnit("meter ** -0.5")
