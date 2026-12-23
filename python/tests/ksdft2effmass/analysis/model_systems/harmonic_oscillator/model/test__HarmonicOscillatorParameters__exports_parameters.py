"""Software verification of HarmonicOscillatorParameters.

Evidence profile: routine

Scope: exports parameters.
"""

import pytest

from ksdft2effmass.analysis import model_systems
from ksdft2effmass.analysis.model_systems.harmonic_oscillator import (
    HarmonicOscillatorParameters,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = HarmonicOscillatorParameters


class TestHarmonicOscillatorParameters:
    """Own this HarmonicOscillatorParameters requirement."""

    def test__HarmonicOscillatorParameters__exports_parameters(self) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-HO-001

        Requirement: HarmonicOscillatorParameters is available through the supported
        public model-systems import surface.

        Acceptance: The package binding is the documented class object.
        """
        assert model_systems.HarmonicOscillatorParameters is (
            HarmonicOscillatorParameters
        )
