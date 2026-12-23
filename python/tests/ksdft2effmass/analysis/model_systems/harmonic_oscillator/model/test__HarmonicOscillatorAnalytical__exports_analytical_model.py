"""Software verification of HarmonicOscillatorAnalytical.

Evidence profile: routine

Scope: exports analytical model.
"""

import pytest

from ksdft2effmass.analysis import model_systems
from ksdft2effmass.analysis.model_systems.harmonic_oscillator import (
    HarmonicOscillatorAnalytical,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = HarmonicOscillatorAnalytical


class TestHarmonicOscillatorAnalytical:
    """Own this HarmonicOscillatorAnalytical requirement."""

    def test__HarmonicOscillatorAnalytical__exports_analytical_model(self) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-HO-009

        Requirement: HarmonicOscillatorAnalytical is available from the supported
        model-systems package.

        Acceptance: The package binding is the documented class object.
        """
        assert (
            model_systems.HarmonicOscillatorAnalytical is HarmonicOscillatorAnalytical
        )
