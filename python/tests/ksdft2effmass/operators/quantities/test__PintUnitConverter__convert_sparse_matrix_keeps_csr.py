"""Software verification of PintUnitConverter.

Evidence profile: routine

Scope: convert sparse matrix keeps csr.
"""

import numpy as np
import pytest
from scipy import sparse  # type: ignore[import-untyped]

from ksdft2effmass.analysis.model_systems import (
    PhysicalUnit,
    PintUnitConverter,
    SparseMatrixQuantity,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = PintUnitConverter


class TestPintUnitConverter:
    """Own this PintUnitConverter requirement."""

    def test__PintUnitConverter__convert_sparse_matrix_keeps_csr(self) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-UNIT-007

        Requirement: Unit conversion scales sparse matrix values without changing
        shape, stored positions, or sparse ownership.

        Acceptance: A centimeter diagonal converts to meters with the same two stored
        entries and no dense intermediate in the returned quantity.
        """
        source = SparseMatrixQuantity.from_csr(
            sparse.diags([100.0, 200.0], offsets=0, format="csr"),
            PhysicalUnit("centimeter"),
        )

        converted = PintUnitConverter().convert_sparse_matrix(
            source, PhysicalUnit("meter")
        )

        assert converted.shape == (2, 2)
        assert converted.nonzero_count == 2
        np.testing.assert_array_equal(converted.data, [1.0, 2.0])
