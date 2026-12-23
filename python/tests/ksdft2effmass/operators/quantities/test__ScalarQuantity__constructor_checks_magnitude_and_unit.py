"""Software verification of ScalarQuantity.

Evidence profile: routine

Scope: constructor checks magnitude and unit.
"""

import pytest

from ksdft2effmass.analysis import model_systems
from ksdft2effmass.analysis.model_systems import ScalarQuantity, Unitless

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = ScalarQuantity


class TestScalarQuantity:
    """Own this ScalarQuantity requirement."""

    def test__ScalarQuantity__constructor_checks_magnitude_and_unit(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-UNIT-003

        Requirement: ScalarQuantity binds one finite built-in float to one explicit
        supported unit.

        Acceptance: The public export is exact, one Unitless value is retained, and a
        nonfinite magnitude is rejected.
        """
        assert model_systems.ScalarQuantity is ScalarQuantity
        assert ScalarQuantity(1.0, Unitless()) == ScalarQuantity(1.0, Unitless())
        with pytest.raises(ValueError, match="finite"):
            ScalarQuantity(float("nan"), Unitless())
