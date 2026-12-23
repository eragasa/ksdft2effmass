"""Software verification of scalar QoI contracts.

Evidence profile: routine

Keep failed evaluation metadata without supplying a value.
No calculator or evaluator runs; all observations and identities are synthetic.
"""

from dataclasses import replace

import pytest

from ksdft2effmass.analysis.qoi import (
    QuantityOfInterestEvaluationFailureCode,
    QuantityOfInterestEvaluatorIdentity,
    ScalarQuantityOfInterestEvaluationFailure,
)
from ksdft2effmass.workflows import ResultObjectIdentity

from .resources.reference_target_cases import make_definition

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = ScalarQuantityOfInterestEvaluationFailure


class TestScalarQuantityOfInterestEvaluationFailure:
    """Keep failed evaluation metadata without supplying a value."""

    def test__ScalarQuantityOfInterestEvaluationFailure__constructor_keeps_failure(
        self,
    ) -> None:
        """Evidence ID: SV-QOI-REFERENCE-006

        Keep failed evaluation metadata without supplying a value.
        """
        definition = make_definition()
        failure = ScalarQuantityOfInterestEvaluationFailure(
            identity=ResultObjectIdentity("evaluation.failure.v1"),
            quantity=definition,
            source_observation_set_result_identity=ResultObjectIdentity(
                "observations.silicon.dft.v1"
            ),
            evaluator_identity=definition.evaluator_identity,
            code=QuantityOfInterestEvaluationFailureCode.INCOMPATIBLE,
            detail="energy-reference conventions differ",
        )

        assert failure.quantity == definition
        assert failure.code is QuantityOfInterestEvaluationFailureCode.INCOMPATIBLE
        assert failure.detail == "energy-reference conventions differ"
        assert not hasattr(failure, "value")
        with pytest.raises(ValueError, match="detail must not be empty"):
            replace(failure, detail="")
        with pytest.raises(ValueError, match="must equal"):
            replace(
                failure,
                evaluator_identity=QuantityOfInterestEvaluatorIdentity("other.v1"),
            )
