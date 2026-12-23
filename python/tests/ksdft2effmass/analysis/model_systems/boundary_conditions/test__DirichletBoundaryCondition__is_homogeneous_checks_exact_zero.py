"""Software verification of DirichletBoundaryCondition.

Evidence profile: routine

Scope: is homogeneous checks exact zero.
"""

import pytest

from ksdft2effmass.analysis import model_systems
from ksdft2effmass.analysis.model_systems import (
    DirichletBoundaryCondition,
    ScalarQuantity,
    Unitless,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = DirichletBoundaryCondition


class TestDirichletBoundaryCondition:
    """Own this DirichletBoundaryCondition requirement."""

    def test__DirichletBoundaryCondition__is_homogeneous_checks_exact_zero(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-BC-001

        Requirement: DirichletBoundaryCondition retains an explicit unit-aware value
        and classifies exact zero as homogeneous.

        Acceptance: The package export is exact, zero Unitless is homogeneous, and a
        nonzero Unitless value is not homogeneous.
        """
        assert model_systems.DirichletBoundaryCondition is DirichletBoundaryCondition
        assert DirichletBoundaryCondition(
            ScalarQuantity(0.0, Unitless())
        ).is_homogeneous
        assert not DirichletBoundaryCondition(
            ScalarQuantity(1.0, Unitless())
        ).is_homogeneous
