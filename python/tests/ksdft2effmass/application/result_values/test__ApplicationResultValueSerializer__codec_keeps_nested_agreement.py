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

import base64
import hashlib
import json
from typing import cast

import pytest

from ksdft2effmass.application import ApplicationResultValueSerializer
from ksdft2effmass.workflows import (
    NormalizedObservationSet,
    ResultObjectContentIdentity,
    ResultObjectDomainIdentity,
    ResultObjectIdentity,
    ResultObjectTypeIdentity,
    WorkflowEncodedResultValue,
)

from .application_wire_cases import fixture_envelope, make_codec

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = ApplicationResultValueSerializer
type JsonValue = None | bool | str | list[JsonValue] | dict[str, JsonValue]


class TestApplicationResultValueSerializer:
    """Actual domain codecs, not stand-ins for the selected seven families."""

    def test__ApplicationResultValueSerializer__codec_keeps_nested_agreement(
        self,
    ) -> None:
        """Evidence ID: SV-APPLICATION-RESULT-CODEC-002

        Requirement: Repeated source occurrences retain identical complete envelopes.

        Method: Encode a set's source standalone and compare its literal nested
        envelope.

        Oracle: Fixed source-z metadata and exact decoded base64 in the set fixture.

        Acceptance: Every standalone envelope field equals its nested occurrence.

        Interpretation: Composition does not replace repeated values with identities.

        Limitations: Future aggregate traversal owns rejection across run occurrences.
        """
        codec = make_codec()
        envelope = fixture_envelope("set")
        decoded = codec.decode(envelope)
        assert type(decoded.value) is NormalizedObservationSet
        source = decoded.value.sources[0]
        encoded = codec.encode(source).encoded
        assert encoded is not None
        wire = cast(dict[str, JsonValue], json.loads(envelope.payload))
        fields = wire["fields"]
        assert isinstance(fields, dict)
        sources = fields["sources"]
        assert isinstance(sources, list)
        first = sources[0]
        assert isinstance(first, dict)
        nested = first["fields"]
        assert isinstance(nested, dict)
        payload_record = nested["payload"]
        assert isinstance(payload_record, dict)
        payload_fields = payload_record["fields"]
        assert isinstance(payload_fields, dict)
        text = payload_fields["value"]
        assert isinstance(text, str)
        payload = base64.b64decode(text, validate=True)
        digest = hashlib.sha256(payload).hexdigest()
        assert encoded == WorkflowEncodedResultValue(
            result_identity=ResultObjectIdentity("source-z"),
            concrete_type_identity=ResultObjectTypeIdentity(
                "ksdft2effmass.integration.quantum_espresso.QuantumEspressoExtractedObservationResult:1"
            ),
            owning_domain_identity=ResultObjectDomainIdentity(
                "ksdft2effmass.integration.quantum_espresso"
            ),
            schema_identity="qe-result-value:1",
            content_identity=ResultObjectContentIdentity(
                f"qe-result-value:1:sha256:{digest}"
            ),
            payload=payload,
            payload_digest=digest,
        )
        repeated = codec.decode(encoded)
        assert repeated.status == "decoded"
        assert repeated.value is not None
        assert codec.encode(repeated.value).encoded == encoded
