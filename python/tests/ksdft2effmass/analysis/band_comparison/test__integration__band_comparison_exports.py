"""Software verification of the supported band comparison import route.

Evidence profile: routine

Bounded artifact scope: submodule exports and availability without a calculator.
The check does not run comparison arithmetic or establish scientific claims.
"""

import pytest

from ksdft2effmass.analysis import band_comparison

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]


class TestBandComparisonExports:
    """Own the supported comparison submodule's export inventory."""

    def test__integration__band_comparison_exports(self) -> None:
        """Evidence ID: SV-BAND-COMPARISON-008

        The comparator and all types required to call it or interpret its result
        resolve from the documented module.
        """
        expected = (
            "BandComparisonSpecification",
            "BandEnergyUnit",
            "BandStructureComparator",
            "BandStructureComparisonIssue",
            "BandStructureComparisonIssueCode",
            "BandStructureComparisonOutcome",
            "BandStructureComparisonResult",
            "BandStructureObservation",
            "BandStructureObservationIdentity",
            "DftBackend",
        )

        assert tuple(band_comparison.__all__) == expected
        assert all(hasattr(band_comparison, name) for name in expected)
