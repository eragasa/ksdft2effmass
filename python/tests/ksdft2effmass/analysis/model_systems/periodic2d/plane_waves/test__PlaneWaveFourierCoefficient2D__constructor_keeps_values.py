"""Software verification for ``PlaneWaveFourierCoefficient2D``."""

import pytest

from ksdft2effmass.analysis.model_systems import PlaneWaveFourierCoefficient2D

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]


class TestPlaneWaveFourierCoefficient2D:
    """Verify this PlaneWaveFourierCoefficient2D requirement."""

    def test__PlaneWaveFourierCoefficient2D__constructor_keeps_values(self) -> None:
        """A built-in integer pair and finite complex value are retained exactly."""
        coefficient = PlaneWaveFourierCoefficient2D((1, -2), 0.5 - 0.25j)

        assert coefficient.reciprocal_transfer == (1, -2)
        assert coefficient.value == 0.5 - 0.25j
