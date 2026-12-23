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

from dataclasses import dataclass

import pytest

from ksdft2effmass.application import ApplicationResultValueSerializer
from ksdft2effmass.workflows import ResultObjectIdentity

from .application_wire_cases import make_codec

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = ApplicationResultValueSerializer


class TestApplicationResultValueSerializer:
    """Actual domain codecs, not stand-ins for the selected seven families."""

    def test__ApplicationResultValueSerializer__encode_rejects_lookalikes(self) -> None:
        """Evidence ID: SV-APPLICATION-RESULT-CODEC-006

        Requirement: AbstractResultObject identity conformance alone cannot select a
        branch.

        Method: Encode a local immutable identity-only protocol implementation.

        Oracle: Selected exact concrete families exclude anonymous result substitutes.

        Acceptance: Incompatible outcome contains no envelope.

        Interpretation: No registry or reflection extends the selected coverage.

        Limitations: This tests software support, not scientific result admissibility.
        """

        @dataclass(frozen=True)
        class IdentityOnly:
            identity: ResultObjectIdentity

        with pytest.raises(TypeError, match="ResultObjectIdentity"):
            make_codec().encode(
                IdentityOnly(  # type: ignore[arg-type]
                    ResultObjectIdentity("synthetic-result")
                )
            )
