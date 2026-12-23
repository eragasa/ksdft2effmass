"""Software verification of UniformCartesianGrid2D.

Evidence profile: routine

Scope: shape uses ij order.
"""

import numpy as np
import pytest

from ksdft2effmass.analysis import model_systems
from ksdft2effmass.analysis.model_systems import (
    ScalarQuantity,
    UniformCartesianGrid1D,
    UniformCartesianGrid2D,
    Unitless,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = UniformCartesianGrid2D


class TestUniformCartesianGrid2D:
    """Own this UniformCartesianGrid2D requirement."""

    def test__UniformCartesianGrid2D__shape_uses_ij_order(self) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-GRID-003

        Requirement: The public two-dimensional grid composes two compatible axes and
        declares ``ij`` indexing with row-major flattening.

        Acceptance: Axes with five and three points produce shape ``(5,3)``, interior
        shape ``(3,1)``, ``ij`` indexing, and ``C`` flattening.
        """
        assert model_systems.UniformCartesianGrid2D is UniformCartesianGrid2D
        first = UniformCartesianGrid1D(
            ScalarQuantity(-1.0, Unitless()),
            ScalarQuantity(1.0, Unitless()),
            ScalarQuantity(0.5, Unitless()),
        )
        second = UniformCartesianGrid1D(
            ScalarQuantity(0.0, Unitless()),
            ScalarQuantity(1.0, Unitless()),
            ScalarQuantity(0.5, Unitless()),
        )

        grid = UniformCartesianGrid2D(first, second)

        assert grid.shape == (5, 3)
        assert grid.interior_shape == (3, 1)
        assert grid.indexing == "ij"
        assert grid.flattening_order == "C"
        axes = grid.coordinate_axes()
        np.testing.assert_array_equal(axes[0].magnitude, first.coordinates().magnitude)
        np.testing.assert_array_equal(axes[1].magnitude, second.coordinates().magnitude)
