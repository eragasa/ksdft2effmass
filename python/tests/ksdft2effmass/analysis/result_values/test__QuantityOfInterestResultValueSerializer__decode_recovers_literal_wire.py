"""Software verification of QuantityOfInterestResultValueSerializer.

Evidence profile: claim_bearing

Scope: decode recovers literal wire.
"""

import pytest

from ksdft2effmass.analysis import (
    QuantityOfInterestResultValueSerializer,
    ScalarQuantityOfInterestValue,
)

from .resources.qoi_wire_cases import (
    fixture_bytes,
    make_envelope,
    make_value,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = QuantityOfInterestResultValueSerializer


class TestQuantityOfInterestResultValueSerializer:
    """Own this QuantityOfInterestResultValueSerializer requirement."""

    def test__QuantityOfInterestResultValueSerializer__decode_recovers_literal_wire(
        self,
    ) -> None:
        """Evidence ID: SV-QOI-CODEC-002

        Requirement: Decode reconstructs complete nominal provenance without coercion.

        Method: Decode the literal wire and compare separately constructed records.

        Oracle: Exact source constructor fields and binary64 negative-zero hex form.

        Acceptance: Concrete type, complete fields and negative zero agree exactly.

        Interpretation: Decode does not rely on an encode-generated expected value.

        Limitations: No numerical evaluation or scientific interpretation is tested.
        """
        result = QuantityOfInterestResultValueSerializer().decode(
            make_envelope(fixture_bytes())
        )
        assert result.status == "decoded"
        assert type(result.value) is ScalarQuantityOfInterestValue
        assert result.value == make_value()
        assert result.value.value.hex() == "-0x0.0p+0"
        assert result.failure is None
