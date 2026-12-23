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

    def test__UniformPeriodicCoordinateBasis2D__constructor_declares_site_basis(
        self,
    ) -> None:
        """A valid basis has exact dimension, spacing, order, and normalization."""
        basis = UniformPeriodicCoordinateBasis2D(2.0 * np.pi, 5, "test.basis")

        assert basis.spacing == 2.0 * np.pi / 5
        assert basis.represented_dimension == 25
        assert basis.site_indices[0] == (0, 0)
        assert basis.site_indices[-1] == (4, 4)
        assert basis.ordering == "x_outer_y_inner"
        assert basis.normalization == "euclidean_site_basis"
