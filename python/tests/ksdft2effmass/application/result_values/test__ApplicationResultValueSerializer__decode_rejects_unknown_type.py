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
from ksdft2effmass.workflows import ResultObjectTypeIdentity

from .application_wire_cases import fixture_envelope, make_codec

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = ApplicationResultValueSerializer


class TestApplicationResultValueSerializer:
    """Actual domain codecs, not stand-ins for the selected seven families."""

    def test__ApplicationResultValueSerializer__decode_rejects_unknown_type(
        self,
    ) -> None:
        """Evidence ID: SV-APPLICATION-RESULT-CODEC-005

        Requirement: Unknown type versions have no dynamically discovered fallback.

        Method: Route a valid payload under an unimplemented concrete version label.

        Oracle: The application uses seven explicit version-one type labels only.

        Acceptance: Incompatible application failure and no value.

        Interpretation: Owning payload plausibility cannot create version support.

        Limitations: This does not define a future migration policy.
        """
        decoded = make_codec().decode(
            replace(
                fixture_envelope("decision"),
                concrete_type_identity=ResultObjectTypeIdentity(
                    "ksdft2effmass.workflows.ScientificDecisionResolution:2"
                ),
            )
        )
        assert decoded.status == "incompatible"
        assert decoded.value is None
        assert decoded.failure is not None
        assert (
            decoded.failure.implementation_identity
            == "ksdft2effmass.application.ApplicationResultValueSerializer:1"
        )
