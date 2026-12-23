"""Software verification of SpectralDispersionContrast.

Evidence profile: routine

Scope: properties report observed contrast.
"""

import pytest

from ksdft2effmass.analysis import SpectralDispersionContrast

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = SpectralDispersionContrast


class TestSpectralDispersionContrast:
    """Own this SpectralDispersionContrast requirement."""

    def test__SpectralDispersionContrast__properties_report_observed_contrast(
        self,
    ) -> None:
        """A low error below 2% and high error above 50% satisfy those bounds."""
        contrast = SpectralDispersionContrast(0.01, 0.60, 0.02, 0.50)

        assert contrast.low_mode_condition_satisfied
        assert contrast.high_mode_condition_satisfied
        assert contrast.is_observed
        assert contrast.error_difference == pytest.approx(0.59)
