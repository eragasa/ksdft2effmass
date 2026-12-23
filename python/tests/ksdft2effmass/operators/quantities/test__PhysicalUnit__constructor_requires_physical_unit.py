"""Software verification of PhysicalUnit.

Evidence profile: routine

Scope: constructor requires physical unit.
"""

import pytest

from ksdft2effmass.analysis import model_systems
from ksdft2effmass.analysis.model_systems import PhysicalUnit

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = PhysicalUnit


class TestPhysicalUnit:
    """Own this PhysicalUnit requirement."""

    def test__PhysicalUnit__constructor_requires_physical_unit(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-UNIT-001

        Requirement: PhysicalUnit stores a nonempty physical-unit expression and
        leaves dimensionless values to the distinct Unitless type.

        Acceptance: The public export is exact, meter is retained, and empty or
        dimensionless expressions are rejected.
        """
        assert model_systems.PhysicalUnit is PhysicalUnit
        assert PhysicalUnit("meter").expression == "meter"
        with pytest.raises(ValueError, match="nonempty"):
            PhysicalUnit("")
        with pytest.raises(ValueError, match="require Unitless"):
            PhysicalUnit("dimensionless")
        with pytest.raises(ValueError, match="valid Pint unit"):
            PhysicalUnit("not_a_unit")
