"""Software verification of DirichletInterval.

Evidence profile: routine

Scope: constructor preserves grid and boundary.
"""

import pytest

from ksdft2effmass.analysis import model_systems
from ksdft2effmass.analysis.model_systems import (
    DirichletBoundaryCondition,
    DirichletInterval,
    ScalarQuantity,
    UniformCartesianGrid1D,
    Unitless,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = DirichletInterval


class TestDirichletInterval:
    """Own this DirichletInterval requirement."""

    def test__DirichletInterval__constructor_preserves_grid_and_boundary(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-INTERVAL-001

        Requirement: DirichletInterval owns grid and endpoint-value representation but
        does not impose homogeneous or harmonic-oscillator policy.

        Acceptance: The public class retains a nonhomogeneous condition and reports
        the grid's three interior points exactly.
        """
        assert model_systems.DirichletInterval is DirichletInterval
        grid = UniformCartesianGrid1D(
            ScalarQuantity(-1.0, Unitless()),
            ScalarQuantity(1.0, Unitless()),
            ScalarQuantity(0.5, Unitless()),
        )
        boundary = DirichletBoundaryCondition(ScalarQuantity(2.0, Unitless()))

        interval = DirichletInterval(grid, boundary)

        assert interval.grid is grid
        assert interval.boundary_condition is boundary
        assert interval.interior_points == 3
        assert not interval.boundary_condition.is_homogeneous
