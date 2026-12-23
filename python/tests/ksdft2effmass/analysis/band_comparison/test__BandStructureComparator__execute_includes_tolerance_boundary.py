"""Software verification of caller-aligned band comparison.

Evidence profile: routine

Bounded artifact scope: classify the stored maximum at the float tolerance.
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
    """Classify the stored maximum against the inclusive float tolerance."""

    @pytest.mark.parametrize(
        ("difference_hartree", "expected_within_tolerance"),
        (
            pytest.param(0.005, True, id="below_absolute_tolerance"),
            pytest.param(0.01, True, id="equal_to_absolute_tolerance"),
            pytest.param(0.02, False, id="above_absolute_tolerance"),
        ),
    )
    def test__BandStructureComparator__execute_includes_tolerance_boundary(
        self,
        difference_hartree: float,
        expected_within_tolerance: bool,
    ) -> None:
        """Evidence ID: SV-BAND-COMPARISON-004

        The three cases put the supplied difference below, equal to, or above
        the same stored ``0.01``-hartree tolerance.
        """
        left = make_observation(
            "left", DftBackend.QUANTUM_ESPRESSO, ((0.0, 1.0), (2.0, 3.0))
        )
        right = make_observation(
            "right",
            DftBackend.ABINIT,
            ((difference_hartree, 1.0), (2.0, 3.0)),
        )

        result = BandStructureComparator().execute(left, right, make_specification())

        assert result.outcome is BandStructureComparisonOutcome.COMPARED
        assert result.maximum_absolute_difference_hartree == difference_hartree
        assert result.within_eigenvalue_tolerance is expected_within_tolerance
        assert result.issues == ()
