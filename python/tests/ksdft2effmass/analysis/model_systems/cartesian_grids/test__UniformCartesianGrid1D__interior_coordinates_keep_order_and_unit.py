"""Software verification of UniformCartesianGrid1D.

Evidence profile: routine

Scope: interior coordinates keep order and unit.
"""

import numpy as np
import pytest

from ksdft2effmass.analysis.model_systems import (
    ScalarQuantity,
    UniformCartesianGrid1D,
    Unitless,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = UniformCartesianGrid1D


class TestUniformCartesianGrid1D:
    """Own this UniformCartesianGrid1D requirement."""

    def test__UniformCartesianGrid1D__interior_coordinates_keep_order_and_unit(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-GRID-002

        Requirement: A one-dimensional grid includes both boundaries, exposes its
        ordered interior coordinates, and rejects a nondivisible requested spacing.

        Acceptance: ``[-1,1]`` with spacing ``0.5`` has five points and interior
        coordinates ``(-0.5,0,0.5)`` in Unitless; spacing ``0.3`` is rejected.
        """
        grid = UniformCartesianGrid1D(
            ScalarQuantity(-1.0, Unitless()),
            ScalarQuantity(1.0, Unitless()),
            ScalarQuantity(0.5, Unitless()),
        )

        assert grid.point_count == 5
        assert grid.interior_point_count == 3
        assert grid.spacing == ScalarQuantity(0.5, Unitless())
        np.testing.assert_array_equal(
            grid.interior_coordinates().magnitude, [-0.5, 0.0, 0.5]
        )
        with pytest.raises(ValueError, match="must divide"):
            UniformCartesianGrid1D(
                ScalarQuantity(-1.0, Unitless()),
                ScalarQuantity(1.0, Unitless()),
                ScalarQuantity(0.3, Unitless()),
            )
