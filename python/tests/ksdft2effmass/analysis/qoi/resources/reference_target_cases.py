"""Synthetic QoI records; these are not results of any DFT calculation."""

from ksdft2effmass.analysis.qoi import (
    DftReferenceCalculationIdentity,
    DftReferenceCalculatorIdentity,
    DftReferenceMethodIdentity,
    DftScalarQuantityOfInterestReferenceTarget,
    NormalizedObservationRequirementIdentity,
    QuantityOfInterestCompleteness,
    QuantityOfInterestConventionIdentity,
    QuantityOfInterestEvaluatorIdentity,
    QuantityOfInterestIdentity,
    QuantityOfInterestReferenceAssessmentIdentity,
    QuantityOfInterestReferenceTargetIdentity,
    QuantityOfInterestStateSpaceIdentity,
    QuantityOfInterestSubjectIdentity,
    ScalarQuantityOfInterestDefinition,
    ScalarQuantityOfInterestValue,
)
from ksdft2effmass.workflows import (
    ArtifactManifestEntryIdentity,
    ArtifactManifestIdentity,
    ArtifactProducerProvenanceIdentity,
    ResultObjectIdentity,
)


def make_definition() -> ScalarQuantityOfInterestDefinition:
    """Return one complete synthetic scalar-energy QoI definition."""
    return ScalarQuantityOfInterestDefinition(
        identity=QuantityOfInterestIdentity("cohesive-energy-per-atom"),
        subject_identity=QuantityOfInterestSubjectIdentity("silicon.bulk.cell.1"),
        state_space_identity=QuantityOfInterestStateSpaceIdentity(
            "silicon.bulk.ground-state"
        ),
        convention_identity=QuantityOfInterestConventionIdentity(
            "cohesive-energy.reference.v1"
        ),
        evaluator_identity=QuantityOfInterestEvaluatorIdentity(
            "cohesive-energy-evaluator.v1"
        ),
        observation_requirement_identities=(
            NormalizedObservationRequirementIdentity("total-energy"),
            NormalizedObservationRequirementIdentity("isolated-atom-energies"),
            NormalizedObservationRequirementIdentity("atom-counts"),
        ),
        completeness=QuantityOfInterestCompleteness.COMPLETE,
        unit="electron_volt_per_atom",
    )


def make_evaluation(
    *,
    value: float = -4.63,
    evaluator_identity: QuantityOfInterestEvaluatorIdentity | None = None,
) -> ScalarQuantityOfInterestValue:
    """Return one successful synthetic scalar QoI evaluation."""
    definition = make_definition()
    if evaluator_identity is None:
        evaluator_identity = definition.evaluator_identity
    return ScalarQuantityOfInterestValue(
        identity=ResultObjectIdentity("evaluation.silicon.cohesive-energy.v1"),
        quantity=definition,
        source_observation_set_result_identity=ResultObjectIdentity(
            "observations.silicon.dft.v1"
        ),
        evaluator_identity=evaluator_identity,
        value=value,
    )


def make_target(
    *,
    value: float = -4.63,
    entries: tuple[ArtifactManifestEntryIdentity, ...] | None = None,
) -> DftScalarQuantityOfInterestReferenceTarget:
    """Return one synthetic DFT-calculated reference target."""
    if entries is None:
        entries = (
            ArtifactManifestEntryIdentity("entry.qe-output"),
            ArtifactManifestEntryIdentity("entry.qe-schema"),
        )
    return DftScalarQuantityOfInterestReferenceTarget(
        identity=QuantityOfInterestReferenceTargetIdentity(
            "target.silicon.cohesive-energy.v1"
        ),
        evaluation=make_evaluation(value=value),
        calculation_identity=DftReferenceCalculationIdentity(
            "calculation.silicon.reference.v1"
        ),
        calculator_identity=DftReferenceCalculatorIdentity("quantum-espresso.7.5"),
        method_identity=DftReferenceMethodIdentity("dft-method.silicon.reference.v1"),
        source_result_identity=ResultObjectIdentity("result.silicon.reference.v1"),
        source_provenance_identity=ArtifactProducerProvenanceIdentity(
            "provenance.silicon.reference.v1"
        ),
        source_artifact_manifest_identity=ArtifactManifestIdentity(
            "manifest.silicon.reference.v1"
        ),
        source_artifact_entry_identities=entries,
        parent_model_assessment_identity=QuantityOfInterestReferenceAssessmentIdentity(
            "assessment.parent-model.silicon.v1"
        ),
        numerical_error_assessment_identity=QuantityOfInterestReferenceAssessmentIdentity(
            "assessment.numerical.silicon.v1"
        ),
    )
