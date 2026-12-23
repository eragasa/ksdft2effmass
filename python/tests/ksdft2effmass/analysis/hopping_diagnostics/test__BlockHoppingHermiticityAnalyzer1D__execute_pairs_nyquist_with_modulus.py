"""Software verification of BlockHoppingHermiticityAnalyzer1D.

Evidence profile: routine

Pair the Nyquist representative with itself under the declared modulus.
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

    def test__BlockHoppingHermiticityAnalyzer1D__execute_pairs_nyquist_with_modulus(
        self,
    ) -> None:
        """Evidence ID: SV-ANALYSIS-PERIODIC-ONE-D-017

        Requirement: Under modulus four, representative ``-2`` is its own opposite.

        Acceptance: A Hermitian Nyquist block and conjugate nearest neighbors pass.
        """
        model = BlockHoppingModel1D(
            ScalarQuantity(1.0, Unitless()),
            (-2, -1, 0, 1),
            (
                ComplexMatrixQuantity(
                    np.asarray([[0.2]], dtype=np.complex128), Unitless()
                ),
                ComplexMatrixQuantity(np.asarray([[0.5 + 0.1j]]), Unitless()),
                ComplexMatrixQuantity(
                    np.asarray([[2.0]], dtype=np.complex128), Unitless()
                ),
                ComplexMatrixQuantity(np.asarray([[0.5 - 0.1j]]), Unitless()),
            ),
        )

        result = BlockHoppingHermiticityAnalyzer1D().execute(
            model, ScalarQuantity(1.0e-14, Unitless()), 4
        )

        assert result.paired_representatives == (-2, -1, 0, 1)
        assert result.missing_opposite_representatives == ()
        assert result.maximum_frobenius_defect.magnitude == 0.0
        assert result.passes
