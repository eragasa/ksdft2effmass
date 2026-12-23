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

    def test__UniformPeriodicCoordinateBasis2D__constructor_rejects_nonfloat_period(
        self,
    ) -> None:
        """Booleans, integers, and numeric strings are not coordinate-period floats."""
        for invalid in (True, 1, "1.0"):
            with pytest.raises(TypeError, match="coordinate_period"):
                UniformPeriodicCoordinateBasis2D(
                    invalid,  # type: ignore[arg-type]
                    5,
                    "test.basis",
                )
