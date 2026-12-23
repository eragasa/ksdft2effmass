"""Software verification of SpectralDispersionContrast.

Evidence profile: routine

Scope: properties keep failed high mode.
"""

import pytest

from ksdft2effmass.analysis import SpectralDispersionContrast

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = SpectralDispersionContrast


class TestSpectralDispersionContrast:
    """Own this SpectralDispersionContrast requirement."""

    def test__SpectralDispersionContrast__properties_keep_failed_high_mode(
        self,
    ) -> None:
        """The result remains descriptive when one supplied condition is false."""
        contrast = SpectralDispersionContrast(0.01, 0.40, 0.02, 0.50)

        assert contrast.low_mode_condition_satisfied
        assert not contrast.high_mode_condition_satisfied
        assert not contrast.is_observed
