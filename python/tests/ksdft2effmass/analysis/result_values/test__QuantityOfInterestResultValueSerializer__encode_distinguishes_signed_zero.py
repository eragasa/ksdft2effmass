"""Software verification of QuantityOfInterestResultValueSerializer.

Evidence profile: claim_bearing

Scope: encode distinguishes signed zero.
"""

from dataclasses import replace

import pytest

from ksdft2effmass.analysis import (
    QuantityOfInterestResultValueSerializer,
)

from .resources.qoi_wire_cases import (
    make_value,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = QuantityOfInterestResultValueSerializer


class TestQuantityOfInterestResultValueSerializer:
    """Own this QuantityOfInterestResultValueSerializer requirement."""

    def test__QuantityOfInterestResultValueSerializer__encode_distinguishes_signed_zero(
        self,
    ) -> None:
        """Evidence ID: SV-QOI-CODEC-008

        Requirement: The complete content digest binds the scalar, not just identity.

        Method: Encode signed-zero variants with all nominal identities unchanged.

        Oracle: Binary64 signed-zero hex strings are distinct exact representations.

        Acceptance: Equal logical identities retain different bytes/content labels.

        Interpretation: A logical identity does not collapse distinct scalar values.

        Limitations: Aggregate-level repeated-occurrence checking is not implemented.
        """
        codec = QuantityOfInterestResultValueSerializer()
        first = codec.encode(make_value()).encoded
        second = codec.encode(replace(make_value(), value=0.0)).encoded
        assert first is not None and second is not None
        assert first.result_identity == second.result_identity
        assert first.payload != second.payload
        assert first.content_identity != second.content_identity
