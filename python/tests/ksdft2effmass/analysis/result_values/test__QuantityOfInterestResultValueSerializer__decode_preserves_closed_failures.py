"""Software verification of QuantityOfInterestResultValueSerializer.

Evidence profile: claim_bearing

Scope: decode preserves closed failures.
"""

import pytest

from ksdft2effmass.analysis import (
    QuantityOfInterestEvaluationFailureCode,
    QuantityOfInterestResultValueSerializer,
    ScalarQuantityOfInterestEvaluationFailure,
)

from .resources.qoi_wire_cases import (
    make_value,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = QuantityOfInterestResultValueSerializer


class TestQuantityOfInterestResultValueSerializer:
    """Own this QuantityOfInterestResultValueSerializer requirement."""

    @pytest.mark.parametrize(
        "code",
        [
            pytest.param(
                QuantityOfInterestEvaluationFailureCode.UNAVAILABLE, id="unavailable"
            ),
            pytest.param(
                QuantityOfInterestEvaluationFailureCode.INCOMPLETE, id="incomplete"
            ),
            pytest.param(
                QuantityOfInterestEvaluationFailureCode.INCOMPATIBLE, id="incompatible"
            ),
            pytest.param(QuantityOfInterestEvaluationFailureCode.INVALID, id="invalid"),
            pytest.param(QuantityOfInterestEvaluationFailureCode.ERROR, id="error"),
        ],
    )
    def test__QuantityOfInterestResultValueSerializer__decode_preserves_closed_failures(
        self, code: QuantityOfInterestEvaluationFailureCode
    ) -> None:
        """Evidence ID: SV-QOI-CODEC-003

        Requirement: Failure serialization never substitutes a successful scalar.

        Method: Encode and decode explicit failures with the complete quantity.

        Oracle: Independent input records and the closed scalar-failure contract.

        Acceptance: Exact failure record returns with no fabricated scalar field.

        Interpretation: All five evaluation-failure variants remain distinct data.

        Limitations: Round trip alone does not establish an independent wire oracle.
        """
        source = make_value()
        value = ScalarQuantityOfInterestEvaluationFailure(
            source.identity,
            source.quantity,
            source.source_observation_set_result_identity,
            source.evaluator_identity,
            code,
            "synthetic unavailable observation",
        )
        codec = QuantityOfInterestResultValueSerializer()
        encoded = codec.encode(value)
        assert encoded.encoded is not None
        decoded = codec.decode(encoded.encoded)
        assert decoded.status == "decoded"
        assert type(decoded.value) is ScalarQuantityOfInterestEvaluationFailure
        assert decoded.value == value
        assert b'"value":{"fields"' not in encoded.encoded.payload
