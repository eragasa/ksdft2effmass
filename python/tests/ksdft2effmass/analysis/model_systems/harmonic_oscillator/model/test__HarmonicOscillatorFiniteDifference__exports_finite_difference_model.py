"""Software verification of HarmonicOscillatorFiniteDifference.

Evidence profile: routine

Scope: exports finite difference model.
"""

import pytest

from ksdft2effmass.analysis import model_systems
from ksdft2effmass.analysis.model_systems.harmonic_oscillator import (
    HarmonicOscillatorFiniteDifference,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = HarmonicOscillatorFiniteDifference


class TestHarmonicOscillatorFiniteDifference:
    """Own this HarmonicOscillatorFiniteDifference requirement."""

    def test__HarmonicOscillatorFiniteDifference__exports_finite_difference_model(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-HO-011

        Requirement: HarmonicOscillatorFiniteDifference is publicly exported.

        Acceptance: The package binding is the documented class object.
        """
        assert model_systems.HarmonicOscillatorFiniteDifference is (
            HarmonicOscillatorFiniteDifference
        )
