"""Preserve the existing bounded/expensive partition across the test-layout move."""

from pathlib import Path

import pytest

_TEST_ROOT = Path(__file__).resolve().parent
# Exact former cost-gated modules. New tests declare their own cost markers.
_EXPENSIVE_MODULES = frozenset(
    {
        "ksdft2effmass/campaigns/periodic_1d/workflows/test__Periodic1DHoppingReductionWorkflow.py",
        "ksdft2effmass/campaigns/piab1d/input/test__Piab1dStudyInputDeserializer.py",
        "ksdft2effmass/campaigns/piab1d/records/test__Piab1dResidualStudyResult.py",
        "ksdft2effmass/campaigns/piab1d/records/test__Piab1dStudyDefinition.py",
        "ksdft2effmass/campaigns/piab1d/residual_study/test__Piab1dResidualStudyEvaluator.py",
        "ksdft2effmass/campaigns/piab1d/serialization/test__Piab1dStudyResultSerializer.py",
        "ksdft2effmass/campaigns/piab1d/test__Piab1dAuxiliaryCampaigns.py",
        "ksdft2effmass/campaigns/piab1d/verification/core/test__Piab1dResultsVerifier.py",
        "ksdft2effmass/campaigns/research_monograph/impurity_defect_2d/retained_result_plotting/test__StageCParentSvgPlotter.py",
        "ksdft2effmass/campaigns/research_monograph/impurity_defect_2d/test__AcceptedParentStageCAdapterFixtureWorkflow.py",
        "ksdft2effmass/campaigns/research_monograph/impurity_defect_2d/test__AcceptedParentStageCExecutionWorkflow.py",
        "ksdft2effmass/campaigns/research_monograph/impurity_defect_2d/test__AcceptedParentStageCToyWorkflow.py",
        "software_verification/ksdft2effmass/research_monograph/impurity_defect_2d/test__stage_a_execution_contract.py",
        "software_verification/ksdft2effmass/research_monograph/impurity_defect_2d/test__stage_b_execution_contract.py",
        "ksdft2effmass/campaigns/research_monograph/impurity_defect_2d/test__stage_c_protected_operation_contract.py",
        "ksdft2effmass/campaigns/research_monograph/impurity_defect_2d/test__stage_c_result_provenance_contract.py",
        "ksdft2effmass/campaigns/research_monograph/impurity_defect_2d/test__stage_c_source_ownership_contract.py",
        "ksdft2effmass/campaigns/research_monograph/impurity_defect_2d/test__stage_c_toy_contract.py",
        "ksdft2effmass/periodic1d/campaign/composite/adoption/test__Periodic1DCompositeScientificAdoption.py",
        "ksdft2effmass/periodic1d/campaign/composite/campaign/test__Periodic1DCompositeCampaign.py",
        "ksdft2effmass/periodic1d/campaign/composite/correlation_workflow/test__Periodic1DCompositeCampaignWorkflow.py",
        "ksdft2effmass/periodic1d/campaign/composite/definition/test__Periodic1DCompositeCampaignJsonSerializer.py",
        "ksdft2effmass/periodic1d/campaign/composite/numerical_verification/test__Periodic1DCompositeResultVerifier.py",
        "ksdft2effmass/periodic1d/campaign/composite/results/test__Periodic1DCompositeResultJsonSerializer.py",
        "ksdft2effmass/periodic1d/campaign/composite/verified_workflow/test__Periodic1DCompositeVerifiedWorkflow.py",
        "ksdft2effmass/periodic1d/campaign/isolated/adoption/test__Periodic1DIsolatedBandScientificAdoption.py",
        "ksdft2effmass/periodic1d/campaign/isolated/calculation/test__Periodic1DIsolatedBandCalculationWorkflow.py",
        "ksdft2effmass/periodic1d/campaign/isolated/campaign/test__Periodic1DIsolatedBandCampaign.py",
        "ksdft2effmass/periodic1d/campaign/isolated/correlation_workflow/test__Periodic1DIsolatedBandCampaignWorkflow.py",
        "ksdft2effmass/periodic1d/campaign/isolated/definition/test__Periodic1DIsolatedBandCampaignDefinition.py",
        "ksdft2effmass/periodic1d/campaign/isolated/definition/test__Periodic1DIsolatedBandCampaignJsonSerializer.py",
        "ksdft2effmass/periodic1d/campaign/isolated/numerical_verification/test__Periodic1DIsolatedResultVerifier.py",
        "ksdft2effmass/periodic1d/campaign/isolated/results/test__Periodic1DIsolatedBandResultJsonSerializer.py",
        "ksdft2effmass/periodic1d/campaign/isolated/verified_workflow/test__Periodic1DIsolatedVerifiedWorkflow.py",
        "ksdft2effmass/periodic1d/campaign/reduction_challenge/campaign/test__Periodic1DReductionChallengeCampaign.py",
        "ksdft2effmass/periodic1d/campaign/reduction_challenge/numerical_verification/test__Periodic1DReductionChallengeResultVerifier.py",
        "ksdft2effmass/periodic1d/campaign/reduction_challenge/verified_workflow/test__Periodic1DReductionChallengeVerifiedWorkflow.py",
        "ksdft2effmass/periodic1d/campaign/wannier90/correlation/test__Periodic1DWannier90CampaignWorkflow.py",
        "ksdft2effmass/periodic1d/campaign/wannier90/integration/test__Periodic1DWannier90Integration.py",
        "ksdft2effmass/periodic1d/campaign/wannier90/native_artifacts/test__Periodic1DWannier90NativeArtifactWorkflow.py",
        "ksdft2effmass/periodic1d/campaign/wannier90/results/test__Periodic1DWannier90ResultJsonSerializer.py",
        "ksdft2effmass/periodic1d/campaign/wannier90/verification/test__Periodic1DWannier90WilsonVerifier.py",
        "ksdft2effmass/periodic1d/campaign/wannier90/verified_workflow/test__Periodic1DWannier90VerifiedNativeWorkflow.py",
    }
)


@pytest.hookimpl(tryfirst=True)
def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    """Apply the inherited cost boundary before pytest evaluates marker filters."""
    for item in items:
        if item.path.is_relative_to(_TEST_ROOT):
            path = item.path.relative_to(_TEST_ROOT).as_posix()
            if (
                path in _EXPENSIVE_MODULES
                and item.get_closest_marker("expensive") is None
            ):
                item.add_marker(pytest.mark.expensive)
