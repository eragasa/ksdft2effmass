"""Software verification of HarmonicOscillatorNondimensionalizer.

Evidence profile: routine

Scope: execute attaches unitless.
"""

import pytest

from ksdft2effmass.analysis import model_systems
from ksdft2effmass.analysis.model_systems.harmonic_oscillator import (
    HarmonicOscillatorNondimensionalizer,
    ScalarQuantity,
    Unitless,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = HarmonicOscillatorNondimensionalizer


class TestHarmonicOscillatorNondimensionalizer:
    """Own this HarmonicOscillatorNondimensionalizer requirement."""

    def test__HarmonicOscillatorNondimensionalizer__execute_attaches_unitless(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-HO-018

        Requirement: The explicit nondimensionalization boundary preserves declared
        normalized magnitudes and attaches the Unitless type to every parameter.

        Acceptance: The public export is exact and inputs ``(2, 3, 4)`` become exact
        Unitless scalar quantities with those magnitudes.
        """
        assert model_systems.HarmonicOscillatorNondimensionalizer is (
            HarmonicOscillatorNondimensionalizer
        )

        parameters = HarmonicOscillatorNondimensionalizer().execute(2.0, 3.0, 4.0)

        assert parameters.hbar == ScalarQuantity(2.0, Unitless())
        assert parameters.mass == ScalarQuantity(3.0, Unitless())
        assert parameters.omega == ScalarQuantity(4.0, Unitless())
