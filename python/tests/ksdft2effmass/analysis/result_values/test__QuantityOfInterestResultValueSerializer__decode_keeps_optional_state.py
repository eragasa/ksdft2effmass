"""Software verification of QuantityOfInterestResultValueSerializer.

Evidence profile: claim_bearing

Scope: decode keeps optional state.
"""

from dataclasses import replace

import pytest

from ksdft2effmass.analysis import (
    QuantityOfInterestCompleteness,
    QuantityOfInterestResultValueSerializer,
)

from .resources.qoi_wire_cases import (
    make_value,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = QuantityOfInterestResultValueSerializer


class TestQuantityOfInterestResultValueSerializer:
    """Own this QuantityOfInterestResultValueSerializer requirement."""

    def test__QuantityOfInterestResultValueSerializer__decode_keeps_optional_state(
        self,
    ) -> None:
        """Evidence ID: SV-QOI-CODEC-009

        Requirement: The codec preserves null fields and legal completeness variants.

        Method: Encode and decode an explicit alternate legal definition.

        Oracle: The independent complete input definition and optional-field contract.

        Acceptance: Null state and declared-subset completeness survive exactly.

        Interpretation: Optional state does not invent shared-state compatibility.

        Limitations: This is represented state preservation, not evaluator validation.
        """
        value = make_value()
        value = replace(
            value,
            quantity=replace(
                value.quantity,
                state_space_identity=None,
                completeness=QuantityOfInterestCompleteness.DECLARED_SUBSET,
            ),
        )
        codec = QuantityOfInterestResultValueSerializer()
        encoded = codec.encode(value).encoded
        assert encoded is not None
        result = codec.decode(encoded)
        assert result.status == "decoded"
        assert result.value == value
