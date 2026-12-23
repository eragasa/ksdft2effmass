"""Software verification of HarmonicOscillatorComparator.

Evidence profile: routine

Scope: exports comparator.
"""

import pytest

from ksdft2effmass.analysis import model_systems
from ksdft2effmass.analysis.model_systems.harmonic_oscillator import (
    HarmonicOscillatorComparator,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = HarmonicOscillatorComparator


class TestHarmonicOscillatorComparator:
    """Own this HarmonicOscillatorComparator requirement."""

    def test__HarmonicOscillatorComparator__exports_comparator(self) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-HO-007

        Requirement: HarmonicOscillatorComparator is available through the supported
        public model-systems import surface.

        Acceptance: The package binding is the same class object as the documented
        harmonic-oscillator import.
        """
        assert model_systems.HarmonicOscillatorComparator is (
            HarmonicOscillatorComparator
        )
