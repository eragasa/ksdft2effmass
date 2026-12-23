"""Software verification of PintUnitConverter.

Evidence profile: routine

Scope: convert complex matrix keeps values.
"""

import numpy as np
import pytest

from ksdft2effmass.analysis.model_systems import (
    PhysicalUnit,
    PintUnitConverter,
)
from ksdft2effmass.operators import (
    ComplexMatrixQuantity,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = PintUnitConverter


class TestPintUnitConverter:
    """Own this PintUnitConverter requirement."""

    def test__PintUnitConverter__convert_complex_matrix_keeps_values(self) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-UNIT-008

        Requirement: Pint-backed dense conversion scales complex matrix values without
        erasing imaginary components.

        Acceptance: One complex centimeter value converts to meters with both
        components scaled by ``0.01``.
        """
        source = ComplexMatrixQuantity(
            np.array([[100.0 + 200.0j]]), PhysicalUnit("centimeter")
        )

        converted = PintUnitConverter().convert_complex_matrix(
            source, PhysicalUnit("meter")
        )

        np.testing.assert_array_equal(converted.magnitude, [[1.0 + 2.0j]])
