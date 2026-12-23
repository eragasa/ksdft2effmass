"""Software verification of PintUnitConverter.

Evidence profile: routine

Scope: convert complex sparse matrix keeps values.
"""

import numpy as np
import pytest
from scipy import sparse  # type: ignore[import-untyped]

from ksdft2effmass.analysis.model_systems import (
    PhysicalUnit,
    PintUnitConverter,
)
from ksdft2effmass.operators import (
    ComplexSparseMatrixQuantity,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = PintUnitConverter


class TestPintUnitConverter:
    """Own this PintUnitConverter requirement."""

    def test__PintUnitConverter__convert_complex_sparse_matrix_keeps_values(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-UNIT-009

        Requirement: Pint-backed sparse conversion scales complex values without
        erasing imaginary components or changing sparse ownership.

        Acceptance: One stored complex centimeter value converts to meters with both
        components scaled by ``0.01`` and one stored position retained.
        """
        source = ComplexSparseMatrixQuantity.from_csr(
            sparse.csr_array([[100.0 + 200.0j]]), PhysicalUnit("centimeter")
        )

        converted = PintUnitConverter().convert_complex_sparse_matrix(
            source, PhysicalUnit("meter")
        )

        np.testing.assert_array_equal(converted.data, [1.0 + 2.0j])
        assert converted.nonzero_count == 1
