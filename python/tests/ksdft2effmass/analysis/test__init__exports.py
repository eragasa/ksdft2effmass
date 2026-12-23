"""Software verification of the analysis package-root export boundary.

Evidence profile: routine

Bounded artifact scope: keep comparison types in the supported submodule.
"""

import pytest

import ksdft2effmass.analysis as analysis_package

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]


class TestAnalysisExports:
    """Own the boundary between the root and comparison submodule."""

    def test__analysis__exports_exclude_band_comparison_types(
        self,
    ) -> None:
        """Evidence ID: SV-BAND-COMPARISON-006

        The comparison types are not flattened onto the analysis package root.
        This does not assert that the supported submodule is private.
        """
        prohibited_names = {
            "BandComparisonSpecification",
            "BandStructureComparator",
            "BandStructureComparisonIssue",
            "BandStructureComparisonIssueCode",
            "BandStructureComparisonOutcome",
            "BandStructureComparisonResult",
        }

        assert prohibited_names.isdisjoint(vars(analysis_package))
