"""Software verification of SpectralDispersionContrast.

Evidence profile: routine

Scope: constructor rejects nonfloat errors.
"""

import pytest

from ksdft2effmass.analysis import SpectralDispersionContrast

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = SpectralDispersionContrast


class TestSpectralDispersionContrast:
    """Own this SpectralDispersionContrast requirement."""

    @pytest.mark.parametrize(
        "value",
        (True, 1),
        ids=("boolean", "integer"),
    )
    def test__SpectralDispersionContrast__constructor_rejects_nonfloat_errors(
        self, value: bool | int
    ) -> None:
        """Boolean and integer values are not coerced to binary64 relative errors."""
        with pytest.raises(TypeError, match="built-in float"):
            SpectralDispersionContrast(
                value,
                0.60,
                0.02,
                0.50,
            )
