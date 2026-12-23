"""Software verification of caller-aligned band comparison.

Evidence profile: routine

Bounded artifact scope: reject comparisons missing declarations or spectra.
"""

from dataclasses import replace

import pytest

from ksdft2effmass.analysis.band_comparison import (
    BandStructureComparator,
    BandStructureComparisonIssueCode,
    BandStructureComparisonOutcome,
    DftBackend,
)

from .resources.synthetic_band_inputs import make_observation, make_specification

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = BandStructureComparator


class TestBandStructureComparator:
    """Reject comparisons missing declarations or complete tables."""

    def test__BandStructureComparator__execute_rejects_missing_prerequisites(
        self,
    ) -> None:
        """Evidence ID: SV-BAND-COMPARISON-002

        Logical workflow compatibility remains true, but all four missing
        prerequisites are reported and no numerical fields are present.
        """
        left = make_observation("left", DftBackend.QUANTUM_ESPRESSO, None)
        right = make_observation("right", DftBackend.ABINIT, None)
        left = replace(
            left,
            comparison_grid_identity=None,
            pseudopotential_alignment_identity=None,
            energy_alignment_identity=None,
        )
        right = replace(
            right,
            comparison_grid_identity=None,
            pseudopotential_alignment_identity=None,
            energy_alignment_identity=None,
        )

        result = BandStructureComparator().execute(left, right, make_specification())

        assert result.outcome is BandStructureComparisonOutcome.REJECTED
        assert result.workflow_structure_compatible is True
        assert {item.code for item in result.issues} == {
            BandStructureComparisonIssueCode.COMPARISON_GRID_MISMATCH,
            BandStructureComparisonIssueCode.PSEUDOPOTENTIAL_ALIGNMENT_MISSING,
            BandStructureComparisonIssueCode.ENERGY_ALIGNMENT_MISSING,
            BandStructureComparisonIssueCode.COMPLETE_SPECTRUM_UNAVAILABLE,
        }
        assert result.maximum_absolute_difference_hartree is None
        assert result.within_eigenvalue_tolerance is None
