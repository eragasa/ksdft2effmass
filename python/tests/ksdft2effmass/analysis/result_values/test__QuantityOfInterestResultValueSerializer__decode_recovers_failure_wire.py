"""Software verification of QuantityOfInterestResultValueSerializer.

Evidence profile: claim_bearing

Scope: decode recovers failure wire.
"""

from dataclasses import replace

import pytest

from ksdft2effmass.analysis import (
    QuantityOfInterestEvaluationFailureCode,
    QuantityOfInterestResultValueSerializer,
    ScalarQuantityOfInterestEvaluationFailure,
)
from ksdft2effmass.workflows import (
    ResultObjectTypeIdentity,
)

from .resources.qoi_wire_cases import (
    failure_fixture_bytes,
    make_envelope,
    make_value,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = QuantityOfInterestResultValueSerializer


class TestQuantityOfInterestResultValueSerializer:
    """Own this QuantityOfInterestResultValueSerializer requirement."""

    def test__QuantityOfInterestResultValueSerializer__decode_recovers_failure_wire(
        self,
    ) -> None:
        """Evidence ID: SV-QOI-CODEC-011

        Requirement: Complete failure values reconstruct without a scalar substitute.

        Method: Decode the authored failure fixture with an independently bound tag.

        Oracle: Literal result-failure-v1.json and exact input failure fields.

        Acceptance: Literal failure wire yields the independently declared failure.

        Interpretation: Failure reconstruction has an oracle independent of encoding.

        Limitations: Synthetic observation absence is not a calculated result.
        """
        payload = failure_fixture_bytes()
        envelope = replace(
            make_envelope(payload),
            concrete_type_identity=ResultObjectTypeIdentity(
                "ksdft2effmass.analysis.ScalarQuantityOfInterestEvaluationFailure:1"
            ),
        )
        source = make_value()
        expected = ScalarQuantityOfInterestEvaluationFailure(
            source.identity,
            source.quantity,
            source.source_observation_set_result_identity,
            source.evaluator_identity,
            QuantityOfInterestEvaluationFailureCode.UNAVAILABLE,
            "synthetic unavailable observation",
        )
        result = QuantityOfInterestResultValueSerializer().decode(envelope)
        assert result.status == "decoded"
        assert type(result.value) is ScalarQuantityOfInterestEvaluationFailure
        assert result.value == expected
