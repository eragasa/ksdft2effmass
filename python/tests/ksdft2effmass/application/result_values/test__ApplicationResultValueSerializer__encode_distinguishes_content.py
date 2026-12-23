r"""Software verification of ``ApplicationResultValueSerializer``.

Bounded artifact scope: explicit immutable seven-family codec composition.

Evidence profile: claim_bearing

Facet and represented meaning

Seven fixed literal wires establish outward routing and complete nested agreement.

Intrinsic and cross-object scope

This codec binds three exact owners and routes concrete types without discovery.
Owning codecs retain complete field, precision and invariant evidence separately.

VVUQ and scientific exclusions

Software verification only; no composition root, aggregate repository, scientific
execution, numerical validation, authority or human acceptance is established.
"""

from dataclasses import replace

import pytest

from ksdft2effmass.analysis import ScalarQuantityOfInterestValue
from ksdft2effmass.application import ApplicationResultValueSerializer

from .application_wire_cases import fixture_envelope, make_codec

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = ApplicationResultValueSerializer


class TestApplicationResultValueSerializer:
    """Actual domain codecs, not stand-ins for the selected seven families."""

    def test__ApplicationResultValueSerializer__encode_distinguishes_content(
        self,
    ) -> None:
        """Evidence ID: SV-APPLICATION-RESULT-CODEC-003

        Requirement: Equal identities with different content must remain
        distinguishable.

        Method: Encode negative and positive zero under the same scalar identity.

        Oracle: Fixed scalar literal contains negative-zero hexadecimal representation.

        Acceptance: Identity agrees but exact payload, digest and content
        identity differ.

        Interpretation: No identity cache or lossy identity substitution hides
        differences.

        Limitations: This codec has no multi-occurrence run context to reject a pair.
        """
        codec = make_codec()
        envelope = fixture_envelope("scalar")
        decoded = codec.decode(envelope)
        assert type(decoded.value) is ScalarQuantityOfInterestValue
        assert decoded.value.value.hex() == "-0x0.0p+0"
        changed = codec.encode(replace(decoded.value, value=0.0)).encoded
        assert changed is not None
        assert changed.result_identity == envelope.result_identity
        assert changed.payload == envelope.payload.replace(b"-0x0.0p+0", b"0x0.0p+0")
        assert changed.payload_digest != envelope.payload_digest
        assert changed.content_identity != envelope.content_identity
