"""Construct the actual owner codecs and read the original literal wires."""

import hashlib
import json
from pathlib import Path
from typing import cast

from ksdft2effmass.analysis import QuantityOfInterestResultValueSerializer
from ksdft2effmass.application import ApplicationResultValueSerializer
from ksdft2effmass.integration.quantum_espresso import (
    QuantumEspressoResultValueSerializer,
)
from ksdft2effmass.workflows import (
    ResultObjectContentIdentity,
    ResultObjectDomainIdentity,
    ResultObjectIdentity,
    ResultObjectTypeIdentity,
    WorkflowEncodedResultValue,
    WorkflowResultValueSerializer,
)

# Keep the manifest and its owner-relative payload paths at their original locations.
_WIRE_ROOT = (
    Path(__file__).resolve().parents[3] / "software_verification" / "ksdft2effmass"
)


def make_codec() -> ApplicationResultValueSerializer:
    qe = QuantumEspressoResultValueSerializer()
    return ApplicationResultValueSerializer(
        workflow_codec=WorkflowResultValueSerializer(source_codec=qe),
        quantum_espresso_codec=qe,
        quantity_of_interest_codec=QuantityOfInterestResultValueSerializer(),
    )


def fixture_envelope(family: str) -> WorkflowEncodedResultValue:
    manifest = cast(
        dict[str, dict[str, str]],
        json.loads(
            (_WIRE_ROOT / "application/resources/result-values-v1.json").read_bytes()
        ),
    )
    entry = manifest[family]
    payload = _WIRE_ROOT.joinpath(entry["path"]).read_bytes()
    assert hashlib.sha256(payload).hexdigest() == entry["payload_digest"]
    return WorkflowEncodedResultValue(
        result_identity=ResultObjectIdentity(entry["result_identity"]),
        concrete_type_identity=ResultObjectTypeIdentity(
            entry["concrete_type_identity"]
        ),
        owning_domain_identity=ResultObjectDomainIdentity(
            entry["owning_domain_identity"]
        ),
        schema_identity=entry["schema_identity"],
        content_identity=ResultObjectContentIdentity(entry["content_identity"]),
        payload=payload,
        payload_digest=entry["payload_digest"],
    )
