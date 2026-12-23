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

from ksdft2effmass.application import ApplicationResultValueSerializer
from ksdft2effmass.workflows import WorkflowPersistenceFailureCode

from .application_wire_cases import fixture_envelope, make_codec

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = ApplicationResultValueSerializer


class TestApplicationResultValueSerializer:
    """Actual domain codecs, not stand-ins for the selected seven families."""

    @pytest.mark.parametrize(
        "family",
        [
            pytest.param("decision", id="workflow_owner"),
            pytest.param("pw", id="qe_owner"),
            pytest.param("scalar", id="analysis_owner"),
        ],
    )
    def test__ApplicationResultValueSerializer__decode_preserves_schema_failure(
        self, family: str
    ) -> None:
        """Evidence ID: SV-APPLICATION-RESULT-CODEC-004

        Requirement: Outward owners retain their unknown-schema incompatibility.

        Method: Route each owning domain's valid envelope with an unsupported schema.

        Oracle: Only the three declared version-one schemas have selected
        implementations.

        Acceptance: Incompatible with unsupported-version evidence and no value.

        Interpretation: Application does not mask or reinterpret owning failures.

        Limitations: Future schema support requires explicit owner implementation.
        """
        decoded = make_codec().decode(
            replace(fixture_envelope(family), schema_identity="future:2")
        )
        assert decoded.status == "incompatible"
        assert decoded.value is None
        assert decoded.failure is not None
        assert (
            decoded.failure.code == WorkflowPersistenceFailureCode.UNSUPPORTED_VERSION
        )
