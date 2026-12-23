"""Synthetic test inputs; construction does not evaluate the algorithm."""

import hashlib
from pathlib import Path

from ksdft2effmass.analysis import (
    NormalizedObservationRequirementIdentity,
    QuantityOfInterestCompleteness,
    QuantityOfInterestConventionIdentity,
    QuantityOfInterestEvaluatorIdentity,
    QuantityOfInterestIdentity,
    QuantityOfInterestStateSpaceIdentity,
    QuantityOfInterestSubjectIdentity,
    ScalarQuantityOfInterestDefinition,
    ScalarQuantityOfInterestValue,
)
from ksdft2effmass.workflows import (
    ResultObjectContentIdentity,
    ResultObjectDomainIdentity,
    ResultObjectIdentity,
    ResultObjectTypeIdentity,
    WorkflowEncodedResultValue,
)

_SHARED_WIRE_RESOURCES = (
    Path(__file__).resolve().parents[4]
    / "software_verification"
    / "ksdft2effmass"
    / "analysis"
    / "resources"
)


def make_value() -> ScalarQuantityOfInterestValue:
    evaluator = QuantityOfInterestEvaluatorIdentity("synthetic-evaluator:7")
    return ScalarQuantityOfInterestValue(
        ResultObjectIdentity("synthetic-result"),
        ScalarQuantityOfInterestDefinition(
            QuantityOfInterestIdentity("synthetic-qoi"),
            QuantityOfInterestSubjectIdentity("synthetic-subject"),
            QuantityOfInterestStateSpaceIdentity("synthetic-space"),
            QuantityOfInterestConventionIdentity("synthetic-convention"),
            evaluator,
            (
                NormalizedObservationRequirementIdentity("second"),
                NormalizedObservationRequirementIdentity("first"),
            ),
            QuantityOfInterestCompleteness.COMPLETE,
            "synthetic-unit",
        ),
        ResultObjectIdentity("synthetic-observations"),
        evaluator,
        -0.0,
    )


def fixture_bytes() -> bytes:
    return (_SHARED_WIRE_RESOURCES / "result-values-v1.json").read_bytes()


def make_envelope(payload: bytes) -> WorkflowEncodedResultValue:
    digest = hashlib.sha256(payload).hexdigest()
    return WorkflowEncodedResultValue(
        result_identity=ResultObjectIdentity("synthetic-result"),
        concrete_type_identity=ResultObjectTypeIdentity(
            "ksdft2effmass.analysis.ScalarQuantityOfInterestValue:1"
        ),
        owning_domain_identity=ResultObjectDomainIdentity("ksdft2effmass.analysis"),
        schema_identity="qoi-result-value:1",
        content_identity=ResultObjectContentIdentity(
            f"qoi-result-value:1:sha256:{digest}"
        ),
        payload=payload,
        payload_digest=digest,
    )


def failure_fixture_bytes() -> bytes:
    """Read the shared authored failure-value wire fixture."""
    return (_SHARED_WIRE_RESOURCES / "result-failure-v1.json").read_bytes()
