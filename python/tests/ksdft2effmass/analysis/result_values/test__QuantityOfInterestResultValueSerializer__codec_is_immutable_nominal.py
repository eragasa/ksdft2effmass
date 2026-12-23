"""Software verification of QuantityOfInterestResultValueSerializer.

Evidence profile: claim_bearing

Scope: codec is immutable nominal.
"""

from dataclasses import FrozenInstanceError

import pytest

from ksdft2effmass.analysis import (
    QuantityOfInterestResultValueSerializer,
)
from ksdft2effmass.workflows import (
    AbstractWorkflowResultValueCodec,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = QuantityOfInterestResultValueSerializer


class TestQuantityOfInterestResultValueSerializer:
    """Own this QuantityOfInterestResultValueSerializer requirement."""

    def test__QuantityOfInterestResultValueSerializer__codec_is_immutable_nominal(
        self,
    ) -> None:
        """Evidence ID: SV-QOI-CODEC-010

        Requirement: The codec exposes no mutable dependency or ambient registry.

        Method: Check the public port and ordinary assignment on the serializer.

        Oracle: The nominal codec ABC and frozen dataclass contract.

        Acceptance: Public codec satisfies the port and rejects field assignment.

        Interpretation: Composition can inject this stateless concrete serializer.

        Limitations: No application composer or complete Workflow repository exists.
        """
        codec = QuantityOfInterestResultValueSerializer()
        assert isinstance(codec, AbstractWorkflowResultValueCodec)
        with pytest.raises((FrozenInstanceError, TypeError, AttributeError)):
            codec.registry = ()  # type: ignore[attr-defined]
