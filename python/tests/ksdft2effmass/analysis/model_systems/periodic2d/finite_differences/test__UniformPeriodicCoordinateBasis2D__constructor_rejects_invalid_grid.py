"""Software verification of uniform periodic coordinate-basis construction.

The synthetic inputs establish strict public scalar boundaries, grid ordering, and
binary64 spacing failure behavior. They do not establish continuum completeness,
quadrature accuracy, scientific validation, uncertainty quantification, or acceptance.
"""

import numpy as np
import pytest

from ksdft2effmass.analysis.model_systems import UniformPeriodicCoordinateBasis2D

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]


class TestUniformPeriodicCoordinateBasis2D:
    """Verify this UniformPeriodicCoordinateBasis2D requirement."""

    def test__UniformPeriodicCoordinateBasis2D__constructor_rejects_invalid_grid(
        self,
    ) -> None:
        """The supported grid extent is an odd built-in integer of at least five."""
        for invalid in (True, 5.0, "5"):
            with pytest.raises(TypeError, match="points_per_direction"):
                UniformPeriodicCoordinateBasis2D(
                    2.0 * np.pi,
                    invalid,  # type: ignore[arg-type]
                    "test.basis",
                )
        for invalid in (3, 6):
            with pytest.raises(ValueError, match="odd and at least five"):
                UniformPeriodicCoordinateBasis2D(
                    2.0 * np.pi,
                    invalid,
                    "test.basis",
                )
