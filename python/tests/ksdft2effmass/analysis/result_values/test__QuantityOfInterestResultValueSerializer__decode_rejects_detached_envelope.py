"""Software verification of QuantityOfInterestResultValueSerializer.

Evidence profile: claim_bearing

Scope: decode rejects detached envelope.
"""

from dataclasses import replace

import pytest

from ksdft2effmass.analysis import (
    QuantityOfInterestResultValueSerializer,
)
from ksdft2effmass.workflows import (
    ResultObjectContentIdentity,
    ResultObjectDomainIdentity,
    ResultObjectIdentity,
    ResultObjectTypeIdentity,
    WorkflowPersistenceFailureCode,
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
        "field,label,status,code",
        [
            pytest.param(
                "schema",
                "qoi-result-value:2",
                "incompatible",
                WorkflowPersistenceFailureCode.UNSUPPORTED_VERSION,
                id="unknown_schema",
            ),
            pytest.param(
                "type",
                "ksdft2effmass.analysis.ScalarQuantityOfInterestValue:2",
                "incompatible",
                WorkflowPersistenceFailureCode.UNSUPPORTED_TYPE,
                id="unknown_type_version",
            ),
            pytest.param(
                "domain",
                "other-domain",
                "corrupt",
                WorkflowPersistenceFailureCode.IDENTITY_MISMATCH,
                id="detached_domain",
            ),
            pytest.param(
                "identity",
                "other-result",
                "corrupt",
                WorkflowPersistenceFailureCode.IDENTITY_MISMATCH,
                id="detached_identity",
            ),
            pytest.param(
                "content",
                "opaque-other-content",
                "corrupt",
                WorkflowPersistenceFailureCode.CONTENT_MISMATCH,
                id="detached_content",
            ),
        ],
    )
    def test__QuantityOfInterestResultValueSerializer__decode_rejects_detached_envelope(
        self, field: str, label: str, status: str, code: WorkflowPersistenceFailureCode
    ) -> None:
        """Evidence ID: SV-QOI-CODEC-006

        Requirement: Detached or unsupported metadata cannot reconstruct success.

        Method: Substitute one field around otherwise identical literal bytes.

        Oracle: Version-one domain, type and content binding contract.

        Acceptance: Expected closed category/code returns without a result value.

        Interpretation: Every outward envelope identity participates in decoding.

        Limitations: Labels and hashes provide consistency, not authentication.
        """
        envelope = make_envelope(fixture_bytes())
        if field == "schema":
            envelope = replace(envelope, schema_identity=label)
        elif field == "type":
            envelope = replace(
                envelope, concrete_type_identity=ResultObjectTypeIdentity(label)
            )
        elif field == "domain":
            envelope = replace(
                envelope, owning_domain_identity=ResultObjectDomainIdentity(label)
            )
        elif field == "identity":
            envelope = replace(envelope, result_identity=ResultObjectIdentity(label))
        else:
            envelope = replace(
                envelope, content_identity=ResultObjectContentIdentity(label)
            )
        result = QuantityOfInterestResultValueSerializer().decode(envelope)
        assert result.status == status
        assert result.value is None
        assert result.failure is not None and result.failure.code is code
