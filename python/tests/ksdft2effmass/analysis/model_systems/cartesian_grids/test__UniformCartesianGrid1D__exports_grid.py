"""Software verification of UniformCartesianGrid1D.

Evidence profile: routine

Scope: exports grid.
"""

import pytest

from ksdft2effmass.analysis import model_systems
from ksdft2effmass.analysis.model_systems import (
    UniformCartesianGrid1D,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = UniformCartesianGrid1D


class TestUniformCartesianGrid1D:
    """Own this UniformCartesianGrid1D requirement."""

    def test__UniformCartesianGrid1D__exports_grid(self) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-GRID-001

        Requirement: UniformCartesianGrid1D is publicly exported.

        Acceptance: The package binding is the documented class object.
        """
        assert model_systems.UniformCartesianGrid1D is UniformCartesianGrid1D
