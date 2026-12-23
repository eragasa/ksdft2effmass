"""Software verification of QuantityOfInterestResultValueSerializer.

Evidence profile: claim_bearing

Scope: encode matches literal wire.
"""

import pytest

from ksdft2effmass.analysis import (
    QuantityOfInterestResultValueSerializer,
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

    def test__QuantityOfInterestResultValueSerializer__encode_matches_literal_wire(
        self,
    ) -> None:
        """Evidence ID: SV-QOI-CODEC-001

        Requirement: Encoding preserves complete concrete scalar content canonically.

        Method: Encode independently constructed records and compare a literal wire.

        Oracle: Hand-authored result-values-v1.json with explicit tags and field order.

        Acceptance: Exact literal bytes and independently bound envelope agree.

        Interpretation: All declared scalar and definition fields are encoded.

        Limitations: This synthetic wire is not a calculated physical value.
        """
        result = QuantityOfInterestResultValueSerializer().encode(make_value())
        assert result.status == "encoded"
        assert result.failure is None
        assert result.encoded == make_envelope(fixture_bytes())
