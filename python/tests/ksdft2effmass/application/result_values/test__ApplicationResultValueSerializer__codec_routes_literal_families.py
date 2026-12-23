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

import pytest

from ksdft2effmass.analysis import (
    ScalarQuantityOfInterestEvaluationFailure,
    ScalarQuantityOfInterestValue,
)
from ksdft2effmass.application import ApplicationResultValueSerializer
from ksdft2effmass.integration.quantum_espresso import (
    QuantumEspressoBandsResult,
    QuantumEspressoExtractedObservationResult,
    QuantumEspressoPwResult,
)
from ksdft2effmass.workflows import (
    NormalizedObservationSet,
    ScientificDecisionResolution,
)

from .application_wire_cases import fixture_envelope, make_codec

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = ApplicationResultValueSerializer
type SupportedValue = (
    ScientificDecisionResolution
    | NormalizedObservationSet
    | QuantumEspressoPwResult
    | QuantumEspressoBandsResult
    | QuantumEspressoExtractedObservationResult
    | ScalarQuantityOfInterestValue
    | ScalarQuantityOfInterestEvaluationFailure
)


class TestApplicationResultValueSerializer:
    """Actual domain codecs, not stand-ins for the selected seven families."""

    @pytest.mark.parametrize(
        "family,expected_type",
        [
            pytest.param(
                "decision", ScientificDecisionResolution, id="scientific_decision"
            ),
            pytest.param("set", NormalizedObservationSet, id="normalized_set"),
            pytest.param("pw", QuantumEspressoPwResult, id="qe_pw"),
            pytest.param("bands", QuantumEspressoBandsResult, id="qe_bands"),
            pytest.param(
                "observation",
                QuantumEspressoExtractedObservationResult,
                id="qe_observation",
            ),
            pytest.param("scalar", ScalarQuantityOfInterestValue, id="scalar_success"),
            pytest.param(
                "failure",
                ScalarQuantityOfInterestEvaluationFailure,
                id="scalar_failure",
            ),
        ],
    )
    def test__ApplicationResultValueSerializer__codec_routes_literal_families(
        self, family: str, expected_type: type[SupportedValue]
    ) -> None:
        """Evidence ID: SV-APPLICATION-RESULT-CODEC-001

        Requirement: Exactly seven concrete families route to their actual owners.

        Method: Decode each independently fixed wire and encode its concrete result.

        Oracle: Literal payloads and fixed metadata manifest, not generated round trips.

        Acceptance: Exact concrete type, result identity and complete envelope agree.

        Interpretation: Both routes retain complete owning envelopes unchanged.

        Limitations: Domain codec tests own independent complete-field reconstruction.
        """
        envelope = fixture_envelope(family)
        codec = make_codec()
        decoded = codec.decode(envelope)
        assert decoded.status == "decoded"
        assert type(decoded.value) is expected_type
        assert decoded.value is not None
        assert decoded.value.identity == envelope.result_identity
        encoded = codec.encode(decoded.value)
        assert encoded.status == "encoded"
        assert encoded.encoded == envelope
