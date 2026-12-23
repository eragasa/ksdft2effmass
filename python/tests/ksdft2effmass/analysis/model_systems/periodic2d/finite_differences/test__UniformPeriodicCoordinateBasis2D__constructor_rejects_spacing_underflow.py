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

    def test__UniformPeriodicCoordinateBasis2D__constructor_rejects_spacing_underflow(
        self,
    ) -> None:
        """Reject a positive period whose division cannot retain positive spacing."""
        minimum_positive = float(np.nextafter(0.0, 1.0))

        with pytest.raises(OverflowError, match="spacing underflows"):
            UniformPeriodicCoordinateBasis2D(minimum_positive, 5, "test.basis")
