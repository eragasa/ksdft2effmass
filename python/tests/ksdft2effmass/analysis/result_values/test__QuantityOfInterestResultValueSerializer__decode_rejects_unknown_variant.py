"""Software verification of QuantityOfInterestResultValueSerializer.

Evidence profile: claim_bearing

Scope: decode rejects unknown variant.
"""

import pytest

from ksdft2effmass.analysis import (
    QuantityOfInterestResultValueSerializer,
)

from .resources.qoi_wire_cases import (
    fixture_bytes,
    make_envelope,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = QuantityOfInterestResultValueSerializer


class TestQuantityOfInterestResultValueSerializer:
    """Own this QuantityOfInterestResultValueSerializer requirement."""

    def test__QuantityOfInterestResultValueSerializer__decode_rejects_unknown_variant(
        self,
    ) -> None:
        """Evidence ID: SV-QOI-CODEC-013

        Requirement: A known scalar schema admits only its closed completeness enum.

        Method: Substitute an unknown enum label in an otherwise literal valid wire.

        Oracle: The two exact QuantityOfInterestCompleteness variants.

        Acceptance: Decode returns corrupt with no reconstructed value.

        Interpretation: Unknown enum labels are not silently mapped to a default.

        Limitations: This is a known-schema invariant, not a future schema parser.
        """
        envelope = make_envelope(
            fixture_bytes().replace(b'"complete"', b'"future-completeness"')
        )
        result = QuantityOfInterestResultValueSerializer().decode(envelope)
        assert result.status == "corrupt"
        assert result.value is None
