"""Software verification of MatrixQuantity.

Evidence profile: routine

Scope: constructor copies immutable matrix.
"""

import numpy as np
import pytest

from ksdft2effmass.analysis import model_systems
from ksdft2effmass.analysis.model_systems import MatrixQuantity, PhysicalUnit

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = MatrixQuantity


class TestMatrixQuantity:
    """Own this MatrixQuantity requirement."""

    def test__MatrixQuantity__constructor_copies_immutable_matrix(self) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-UNIT-005

        Requirement: MatrixQuantity owns finite immutable binary64 matrix storage and
        an explicit unit.

        Acceptance: The public export is exact, source mutation cannot alter the
        record, and the physical unit remains attached.
        """
        assert model_systems.MatrixQuantity is MatrixQuantity
        source = np.eye(2)
        quantity = MatrixQuantity(source, PhysicalUnit("joule"))
        source[0, 0] = 2.0
        np.testing.assert_array_equal(quantity.magnitude, np.eye(2))
        assert quantity.unit == PhysicalUnit("joule")
        assert not quantity.magnitude.flags.writeable
