"""Software verification of HarmonicOscillatorComparisonRequest.

Evidence profile: routine

Scope: exports comparison request.
"""

import pytest

from ksdft2effmass.analysis import model_systems
from ksdft2effmass.analysis.model_systems.harmonic_oscillator import (
    HarmonicOscillatorComparisonRequest,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = HarmonicOscillatorComparisonRequest


class TestHarmonicOscillatorComparisonRequest:
    """Own this HarmonicOscillatorComparisonRequest requirement."""

    def test__HarmonicOscillatorComparisonRequest__exports_comparison_request(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-HO-003

        Requirement: HarmonicOscillatorComparisonRequest is available through the
        supported public model-systems import surface.

        Acceptance: The package binding is the same class object as the documented
        harmonic-oscillator import.
        """
        assert model_systems.HarmonicOscillatorComparisonRequest is (
            HarmonicOscillatorComparisonRequest
        )
