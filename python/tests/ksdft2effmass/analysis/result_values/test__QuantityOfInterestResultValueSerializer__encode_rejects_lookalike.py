"""Software verification of QuantityOfInterestResultValueSerializer.

Evidence profile: claim_bearing

Scope: encode rejects identity lookalike.
"""

from dataclasses import dataclass

import pytest

from ksdft2effmass.analysis import (
    QuantityOfInterestResultValueSerializer,
)
from ksdft2effmass.workflows import (
    ResultObjectIdentity,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = QuantityOfInterestResultValueSerializer


class TestQuantityOfInterestResultValueSerializer:
    """Own this QuantityOfInterestResultValueSerializer requirement."""

    def test__QuantityOfInterestResultValueSerializer__encode_rejects_lookalike(
        self,
    ) -> None:
        """Evidence ID: SV-QOI-CODEC-007

        Requirement: Codec coverage must not silently widen to identity substitutes.

        Method: Supply an immutable structural lookalike without nominal inheritance.

        Oracle: The nominal result boundary precedes exact codec-family selection.

        Acceptance: An identity-only lookalike raises ``TypeError``.

        Interpretation: Attribute spelling does not grant result membership.

        Limitations: This does not audit arbitrary third-party codec implementations.
        """

        @dataclass(frozen=True)
        class IdentityOnly:
            identity: ResultObjectIdentity

        with pytest.raises(TypeError, match="ResultObjectIdentity"):
            QuantityOfInterestResultValueSerializer().encode(
                IdentityOnly(  # type: ignore[arg-type]
                    ResultObjectIdentity("synthetic-result")
                )
            )
