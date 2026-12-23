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

from unittest.mock import patch

import pytest

from ksdft2effmass.application import ApplicationResultValueSerializer
from ksdft2effmass.integration.quantum_espresso import (
    QuantumEspressoResultValueSerializer,
)
from ksdft2effmass.workflows import (
    WorkflowPersistenceFailure,
    WorkflowPersistenceFailureCode,
    WorkflowResultValueDecodeResult,
)

from .application_wire_cases import fixture_envelope, make_codec

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = ApplicationResultValueSerializer


class TestApplicationResultValueSerializer:
    """Actual domain codecs, not stand-ins for the selected seven families."""

    def test__ApplicationResultValueSerializer__decode_preserves_owner_failure(
        self,
    ) -> None:
        """Evidence ID: SV-APPLICATION-RESULT-CODEC-009

        Requirement: Application routing preserves the exact owning failure result.

        Method: Inject a closed QE operational failure and decode through application.

        Oracle: Independently constructed status and complete diagnostic record.

        Acceptance: The same failure result is returned without a partial value.

        Interpretation: Composition neither sanitizes away nor invents owner evidence.

        Limitations: This controlled fault is not a scientific or resource-limit result.
        """
        failure = WorkflowPersistenceFailure(
            implementation_identity="qe-test:1",
            phase="decode",
            code=WorkflowPersistenceFailureCode.CODEC_ERROR,
            input_identities=("synthetic-result",),
            expected="complete result",
            observed="operation failed",
            diagnostic="sanitized",
            claim_boundary="software only",
        )
        expected = WorkflowResultValueDecodeResult(status="error", failure=failure)
        with patch.object(
            QuantumEspressoResultValueSerializer, "decode", return_value=expected
        ):
            result = make_codec().decode(fixture_envelope("pw"))
        assert result is expected
        assert result.value is None
