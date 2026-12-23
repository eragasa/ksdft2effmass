"""Software verification of HarmonicOscillatorLadderOperators.

Evidence profile: routine

Scope: exports ladder model.
"""

import pytest

from ksdft2effmass.analysis import model_systems
from ksdft2effmass.analysis.model_systems.harmonic_oscillator import (
    HarmonicOscillatorLadderOperators,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = HarmonicOscillatorLadderOperators


class TestHarmonicOscillatorLadderOperators:
    """Own this HarmonicOscillatorLadderOperators requirement."""

    def test__HarmonicOscillatorLadderOperators__exports_ladder_model(self) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-HO-013

        Requirement: HarmonicOscillatorLadderOperators is publicly exported.

        Acceptance: The package binding is the documented class object.
        """
        assert model_systems.HarmonicOscillatorLadderOperators is (
            HarmonicOscillatorLadderOperators
        )
