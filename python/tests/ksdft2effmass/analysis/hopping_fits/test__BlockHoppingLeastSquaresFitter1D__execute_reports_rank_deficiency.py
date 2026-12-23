"""Software verification of BlockHoppingLeastSquaresFitter1D.

Evidence profile: routine

Report an underdetermined fit without claiming identification.
The synthetic represented result does not establish physical validity.
"""

import numpy as np
import pytest

from ksdft2effmass.analysis.hopping_fits import BlockHoppingLeastSquaresFitter1D
from ksdft2effmass.operators import (
    ComplexMatrixQuantity,
    ScalarQuantity,
    Unitless,
    VectorQuantity,
)
from ksdft2effmass.solid_state import (
    ReciprocalOperatorSamples1D,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = BlockHoppingLeastSquaresFitter1D


class TestBlockHoppingLeastSquaresFitter1D:
    """Own software evidence for ``BlockHoppingLeastSquaresFitter1D``."""

    def test__BlockHoppingLeastSquaresFitter1D__execute_reports_rank_deficiency(
        self,
    ) -> None:
        """Evidence ID: SV-ANALYSIS-PERIODIC-ONE-D-024

        Requirement: An underdetermined fit remains a result with explicit failed
        identification rather than inventing a finite condition number.

        Acceptance: One sample for two representatives has rank one, ``None``
        condition number, and ``is_identified`` false.
        """
        source = ReciprocalOperatorSamples1D(
            VectorQuantity(np.asarray([0.0]), Unitless()),
            ScalarQuantity(1.0, Unitless()),
            (
                ComplexMatrixQuantity(
                    np.asarray([[2.0]], dtype=np.complex128), Unitless()
                ),
            ),
        )

        result = BlockHoppingLeastSquaresFitter1D().execute(
            source, (0, 1), VectorQuantity(np.ones(1), Unitless())
        )

        assert result.design_rank == 1
        assert result.design_condition_number is None
        assert not result.is_identified
