"""Software verification for ``PlaneWaveFourierCoefficient2D``."""

import pytest

from ksdft2effmass.analysis.model_systems import PlaneWaveFourierCoefficient2D

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]


class TestPlaneWaveFourierCoefficient2D:
    """Verify this PlaneWaveFourierCoefficient2D requirement."""

    def test__PlaneWaveFourierCoefficient2D__constructor_rejects_scalar_types(
        self,
    ) -> None:
        """Booleans, NumPy-independent real shorthand, and strings are not coerced."""
        with pytest.raises(TypeError, match="components"):
            PlaneWaveFourierCoefficient2D((True, 0), 1.0 + 0.0j)
        with pytest.raises(TypeError, match="built-in complex"):
            PlaneWaveFourierCoefficient2D((0, 0), 1.0)
