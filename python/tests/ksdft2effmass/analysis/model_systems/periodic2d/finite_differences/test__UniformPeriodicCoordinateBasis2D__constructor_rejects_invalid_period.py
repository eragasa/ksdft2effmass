"""Software verification of uniform periodic coordinate-basis construction.

The synthetic inputs establish strict public scalar boundaries, grid ordering, and
binary64 spacing failure behavior. They do not establish continuum completeness,
quadrature accuracy, scientific validation, uncertainty quantification, or acceptance.
"""

import pytest

from ksdft2effmass.analysis.model_systems import UniformPeriodicCoordinateBasis2D

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]


class TestUniformPeriodicCoordinateBasis2D:
    """Verify this UniformPeriodicCoordinateBasis2D requirement."""

    @pytest.mark.parametrize("period", (0.0, -1.0, float("inf"), float("nan")))
    def test__UniformPeriodicCoordinateBasis2D__constructor_rejects_invalid_period(
        self,
        period: float,
    ) -> None:
        """The coordinate period must be finite and strictly positive."""
        with pytest.raises(ValueError, match="finite and positive"):
            UniformPeriodicCoordinateBasis2D(period, 5, "test.basis")
