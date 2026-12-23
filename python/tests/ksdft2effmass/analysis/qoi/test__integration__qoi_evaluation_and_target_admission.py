"""Software verification of scalar QoI contracts.

Evidence profile: routine

Check invalid evaluation and reference-target admission.
No calculator or evaluator runs; all observations and identities are synthetic.
"""

from dataclasses import replace

import pytest

from ksdft2effmass.analysis.qoi import (
    QuantityOfInterestEvaluationFailureCode,
    QuantityOfInterestEvaluatorIdentity,
    ScalarQuantityOfInterestEvaluationFailure,
)
from ksdft2effmass.workflows import (
    ArtifactManifestEntryIdentity,
    ResultObjectIdentity,
)

from .resources.reference_target_cases import (
    make_definition,
    make_evaluation,
    make_target,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]


class TestQoiEvaluationAndTargetAdmission:
    """Own the coupled evaluation and target-admission cases."""

    def test__integration__qoi_evaluation_and_target_admission(
        self,
    ) -> None:
        """Evidence ID: SV-QOI-REFERENCE-004

        Reject invalid scalar values or evaluator correlation, then reject failed
        evaluations and invalid source-entry tuples at target construction.
        """
        evaluation = make_evaluation()
        target = make_target()
        first = ArtifactManifestEntryIdentity("entry.a")
        second = ArtifactManifestEntryIdentity("entry.b")

        with pytest.raises(TypeError, match="float excluding bool and int"):
            replace(evaluation, value=True)
        with pytest.raises(TypeError, match="float excluding bool and int"):
            replace(evaluation, value=1)
        with pytest.raises(ValueError, match="value must be finite"):
            replace(evaluation, value=float("nan"))
        with pytest.raises(ValueError, match="value must be finite"):
            replace(evaluation, value=float("inf"))
        with pytest.raises(ValueError, match="must equal"):
            replace(
                evaluation,
                evaluator_identity=QuantityOfInterestEvaluatorIdentity("other.v1"),
            )
        failure = ScalarQuantityOfInterestEvaluationFailure(
            identity=ResultObjectIdentity("evaluation.failure.v1"),
            quantity=make_definition(),
            source_observation_set_result_identity=ResultObjectIdentity(
                "observations.silicon.dft.v1"
            ),
            evaluator_identity=make_definition().evaluator_identity,
            code=QuantityOfInterestEvaluationFailureCode.INCOMPLETE,
            detail="required total energy is absent",
        )
        with pytest.raises(TypeError, match="must be ScalarQuantityOfInterestValue"):
            replace(target, evaluation=failure)  # type: ignore[arg-type]
        with pytest.raises(ValueError, match="must not be empty"):
            replace(target, source_artifact_entry_identities=())
        with pytest.raises(ValueError, match="unique and lexically sorted"):
            replace(target, source_artifact_entry_identities=(first, first))
        with pytest.raises(ValueError, match="unique and lexically sorted"):
            replace(target, source_artifact_entry_identities=(second, first))
        with pytest.raises(TypeError, match="must be a tuple"):
            replace(
                target,
                source_artifact_entry_identities=[first],  # type: ignore[arg-type]
            )
