"""Software verification of caller-aligned band comparison.

Evidence profile: routine

Bounded artifact scope: Compare two complete tables paired in the supplied order.
"""

import pytest

from ksdft2effmass.analysis.band_comparison import (
    BandStructureComparator,
    BandStructureComparisonOutcome,
    DftBackend,
)

from .resources.synthetic_band_inputs import make_observation, make_specification

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = BandStructureComparator


class TestBandStructureComparator:
    """Compare two complete tables paired in the supplied order."""

    def test__BandStructureComparator__execute_reports_supplied_maximum(
        self,
    ) -> None:
        """Evidence ID: SV-BAND-COMPARISON-001

        The only differing pair is zero and the supplied Python float ``0.005``
        hartree, so the stored maximum equals that same float.
        """
        left = make_observation(
            "left", DftBackend.QUANTUM_ESPRESSO, ((0.0, 1.0), (2.0, 3.0))
        )
        right = make_observation("right", DftBackend.ABINIT, ((0.005, 1.0), (2.0, 3.0)))

        result = BandStructureComparator().execute(left, right, make_specification())

        assert result.outcome is BandStructureComparisonOutcome.COMPARED
        assert result.workflow_structure_compatible is True
        assert result.maximum_absolute_difference_hartree == 0.005
        assert result.within_eigenvalue_tolerance is True
        assert result.issues == ()
