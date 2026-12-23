"""Software verification of QuantityOfInterestResultValueSerializer.

Evidence profile: claim_bearing

Scope: decode rejects trailing bytes.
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

    @pytest.mark.parametrize(
        "suffix",
        [
            pytest.param(b"\n", id="trailing_newline"),
            pytest.param(b" ", id="trailing_space"),
            pytest.param(b"{}", id="trailing_record"),
        ],
    )
    def test__QuantityOfInterestResultValueSerializer__decode_rejects_trailing_bytes(
        self, suffix: bytes
    ) -> None:
        """Evidence ID: SV-QOI-CODEC-005

        Requirement: Complete decode and re-encode must agree byte for byte.

        Method: Append named byte suffixes to a literal complete representation.

        Oracle: The version-one no-trailing-bytes canonical grammar.

        Acceptance: Any named trailing data yields corrupt without a value.

        Interpretation: JSON parser acceptance does not define canonical bytes.

        Limitations: Does not claim arbitrary text format compatibility.
        """
        result = QuantityOfInterestResultValueSerializer().decode(
            make_envelope(fixture_bytes() + suffix)
        )
        assert result.status == "corrupt"
        assert result.value is None
