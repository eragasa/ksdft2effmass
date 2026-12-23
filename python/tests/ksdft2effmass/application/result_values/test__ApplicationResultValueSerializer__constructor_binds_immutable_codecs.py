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

from dataclasses import FrozenInstanceError, replace

import pytest

from ksdft2effmass.analysis import QuantityOfInterestResultValueSerializer
from ksdft2effmass.application import ApplicationResultValueSerializer
from ksdft2effmass.integration.quantum_espresso import (
    QuantumEspressoResultValueSerializer,
)
from ksdft2effmass.workflows import (
    AbstractWorkflowResultValueCodec,
    WorkflowResultValueSerializer,
)

from .application_wire_cases import fixture_envelope, make_codec

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = ApplicationResultValueSerializer


class TestApplicationResultValueSerializer:
    """Actual domain codecs, not stand-ins for the selected seven families."""

    def test__ApplicationResultValueSerializer__constructor_binds_immutable_codecs(
        self,
    ) -> None:
        """Evidence ID: SV-APPLICATION-RESULT-CODEC-007

        Requirement: Three named immutable dependencies bind the exact QE source owner.

        Method: Inspect bindings, reject reassignment and substitute a wrong source.

        Oracle: Frozen fields and exact Workflow-source/QE concrete-family contract.

        Acceptance: Reassignment and wrong source reject; equivalent QE instances work.

        Interpretation: No ambient configuration, registry or mutable cache is required.

        Limitations: This is minimal codec composition, not an application root.
        """
        codec = make_codec()
        assert isinstance(codec, AbstractWorkflowResultValueCodec)
        assert codec.workflow_codec.source_codec is codec.quantum_espresso_codec
        with pytest.raises(FrozenInstanceError):
            codec.quantum_espresso_codec = QuantumEspressoResultValueSerializer()  # type: ignore[misc]
        equivalent = replace(
            codec, quantum_espresso_codec=QuantumEspressoResultValueSerializer()
        )
        assert equivalent.decode(fixture_envelope("set")).status == "decoded"
        with pytest.raises(TypeError, match="Workflow source codec"):
            replace(
                codec,
                workflow_codec=WorkflowResultValueSerializer(
                    source_codec=QuantityOfInterestResultValueSerializer()
                ),
            )
