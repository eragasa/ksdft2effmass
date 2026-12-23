"""Software verification of the analysis package-root export boundary.

Evidence profile: routine

Bounded artifact scope: the exact supported analysis-root export inventory.
"""

import pytest

import ksdft2effmass.analysis as analysis_package

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]


class TestAnalysisExports:
    """Own supported exports from the analysis package root."""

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

    def test__analysis__exports_match_qoi_and_dft_inventory(self) -> None:
        """Evidence ID: SV-QOI-REFERENCE-005

        Match the supported analysis-root export inventory and keep
        parameter-study types off that root.
        """
        assert analysis_package.__all__ == [
            "DftReferenceCalculationIdentity",
            "DftReferenceCalculatorIdentity",
            "DftReferenceMethodIdentity",
            "DftScalarQuantityOfInterestReferenceTarget",
            "NormalizedObservationRequirementIdentity",
            "ObservedConvergenceOrder",
            "ObservedConvergenceOrderEstimator",
            "ObservedConvergenceOrderResult",
            "QuantityOfInterestCompleteness",
            "QuantityOfInterestConventionIdentity",
            "QuantityOfInterestEvaluationFailureCode",
            "QuantityOfInterestEvaluatorIdentity",
            "QuantityOfInterestIdentity",
            "QuantityOfInterestReferenceAssessmentIdentity",
            "QuantityOfInterestReferenceTargetIdentity",
            "QuantityOfInterestResultValueSerializer",
            "QuantityOfInterestStateSpaceIdentity",
            "QuantityOfInterestSubjectIdentity",
            "ScalarQuantityOfInterestDefinition",
            "ScalarQuantityOfInterestEvaluationFailure",
            "ScalarQuantityOfInterestEvaluationResult",
            "ScalarQuantityOfInterestValue",
            "SpectralDispersionContrast",
        ]
        assert not hasattr(analysis_package, "ParameterStudyRevision")
        assert not hasattr(analysis_package, "FiniteSequenceParameterStudyRefiner")
