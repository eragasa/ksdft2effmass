"""Software verification of HarmonicOscillatorComparisonResult.

Evidence profile: routine

Scope: exports comparison result.
"""

import pytest

from ksdft2effmass.analysis import model_systems
from ksdft2effmass.analysis.model_systems.harmonic_oscillator import (
    HarmonicOscillatorComparisonResult,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = HarmonicOscillatorComparisonResult


class TestHarmonicOscillatorComparisonResult:
    """Own this HarmonicOscillatorComparisonResult requirement."""

    def test__HarmonicOscillatorComparisonResult__exports_comparison_result(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-HO-005

        Requirement: HarmonicOscillatorComparisonResult is available through the
        supported public model-systems import surface.

        Acceptance: The package binding is the same class object as the documented
        harmonic-oscillator import.
        """
        assert model_systems.HarmonicOscillatorComparisonResult is (
            HarmonicOscillatorComparisonResult
        )
