"""Software verification of the compared-result invariant.

Evidence profile: routine

Bounded artifact scope: reject a compared result with incompatible workflow shape.
"""

import pytest

from ksdft2effmass.analysis.band_comparison import (
    BandStructureComparisonOutcome,
    BandStructureComparisonResult,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = BandStructureComparisonResult


class TestBandStructureComparisonResult:
    """Own rejection of an intrinsically inconsistent result variant."""

    def test__BandStructureComparisonResult__constructor_rejects_false_structure(
        self,
    ) -> None:
        """Evidence ID: SV-BAND-COMPARISON-005

        A compared result requires compatible workflow structure even when
        its numerical fields are present and no issues are supplied.
        """
        with pytest.raises(ValueError, match="fields do not match the outcome"):
            BandStructureComparisonResult(
                BandStructureComparisonOutcome.COMPARED,
                False,
                (),
                0.0,
                True,
            )
