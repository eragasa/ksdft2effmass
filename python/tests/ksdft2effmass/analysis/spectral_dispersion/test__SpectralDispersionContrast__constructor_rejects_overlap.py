"""Software verification of SpectralDispersionContrast.

Evidence profile: routine

Scope: constructor rejects overlap.
"""

import pytest

from ksdft2effmass.analysis import SpectralDispersionContrast

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = SpectralDispersionContrast


class TestSpectralDispersionContrast:
    """Own this SpectralDispersionContrast requirement."""

    def test__SpectralDispersionContrast__constructor_rejects_overlap(self) -> None:
        """The declared low and high regimes must be distinct."""
        with pytest.raises(ValueError, match="must exceed"):
            SpectralDispersionContrast(0.01, 0.60, 0.50, 0.50)
