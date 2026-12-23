"""Software verification of PintUnitConverter.

Evidence profile: routine

Scope: convert scalar checks unit and scale.
"""

import pytest

from ksdft2effmass.analysis import model_systems
from ksdft2effmass.analysis.model_systems import (
    PhysicalUnit,
    PintUnitConverter,
    ScalarQuantity,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = PintUnitConverter


class TestPintUnitConverter:
    """Own this PintUnitConverter requirement."""

    def test__PintUnitConverter__convert_scalar_checks_unit_and_scale(self) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-UNIT-006

        Requirement: Unit conversion and dimensional compatibility are delegated to
        Pint rather than a project-owned unit algebra.

        Acceptance: The public export is exact, 100 centimeters converts to one meter,
        and length-to-energy conversion is rejected.
        """
        assert model_systems.PintUnitConverter is PintUnitConverter
        converter = PintUnitConverter()
        converted = converter.convert_scalar(
            ScalarQuantity(100.0, PhysicalUnit("centimeter")),
            PhysicalUnit("meter"),
        )
        assert converted == ScalarQuantity(1.0, PhysicalUnit("meter"))
        with pytest.raises(ValueError, match="incompatible"):
            converter.convert_scalar(
                ScalarQuantity(1.0, PhysicalUnit("meter")),
                PhysicalUnit("joule"),
            )
