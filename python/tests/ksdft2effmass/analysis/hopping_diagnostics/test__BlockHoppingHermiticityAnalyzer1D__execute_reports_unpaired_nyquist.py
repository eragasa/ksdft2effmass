"""Software verification of BlockHoppingHermiticityAnalyzer1D.

Evidence profile: routine

Report the missing exact opposite when no modulus is supplied.
The synthetic represented result does not establish physical validity.
"""

import numpy as np
import pytest

from ksdft2effmass.analysis.hopping_diagnostics import (
    BlockHoppingHermiticityAnalyzer1D,
)
from ksdft2effmass.operators import ComplexMatrixQuantity, ScalarQuantity, Unitless
from ksdft2effmass.solid_state import BlockHoppingModel1D

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = BlockHoppingHermiticityAnalyzer1D


class TestBlockHoppingHermiticityAnalyzer1D:
    """Own software evidence for ``BlockHoppingHermiticityAnalyzer1D``."""

    def test__BlockHoppingHermiticityAnalyzer1D__execute_reports_unpaired_nyquist(
        self,
    ) -> None:
        """Evidence ID: SV-ANALYSIS-PERIODIC-ONE-D-018

        Requirement: Modular equivalence is never inferred when no modulus is declared.

        Acceptance: The centered even-mesh Nyquist representative remains unpaired.
        """
        block = ComplexMatrixQuantity(
            np.asarray([[1.0]], dtype=np.complex128), Unitless()
        )
        model = BlockHoppingModel1D(
            ScalarQuantity(1.0, Unitless()), (-2, -1, 0, 1), (block,) * 4
        )

        result = BlockHoppingHermiticityAnalyzer1D().execute(
            model, ScalarQuantity(0.0, Unitless()), None
        )

        assert result.missing_opposite_representatives == (-2,)
        assert not result.passes
