"""Software verification of Unitless.

Evidence profile: routine

Scope: expression is dimensionless.
"""

import pytest

from ksdft2effmass.analysis import model_systems
from ksdft2effmass.analysis.model_systems import Unitless

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = Unitless


class TestUnitless:
    """Own this Unitless requirement."""

    def test__Unitless__expression_is_dimensionless(self) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-UNIT-002

        Requirement: Unitless is a public unit type rather than absent metadata.

        Acceptance: The public export is exact and a Unitless instance identifies
        Pint's canonical dimensionless expression.
        """
        assert model_systems.Unitless is Unitless
        assert Unitless().expression == "dimensionless"
