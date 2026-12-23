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

from .application_wire_cases import make_codec

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = ApplicationResultValueSerializer


class TestApplicationResultValueSerializer:
    """Actual domain codecs, not stand-ins for the selected seven families."""

    @pytest.mark.parametrize(
        "invalid",
        [
            pytest.param(None, id="null"),
            pytest.param("codec", id="text"),
            pytest.param(True, id="boolean"),
        ],
    )
    def test__ApplicationResultValueSerializer__codec_rejects_wrong_direct_types(
        self, invalid: None | str | bool
    ) -> None:
        """Evidence ID: SV-APPLICATION-RESULT-CODEC-008

        Requirement: Direct semantic type violations raise TypeError without coercion.

        Method: Supply closed invalid inputs to both operations and each dependency.

        Oracle: Exact immutable dependency, result identity and envelope contracts.

        Acceptance: Every invalid direct call raises TypeError.

        Interpretation: Untyped representations never become domain values implicitly.

        Limitations: Intentional static violations are isolated at exact call sites.
        """
        codec = make_codec()
        with pytest.raises(TypeError):
            codec.encode(invalid)  # type: ignore[arg-type]
        with pytest.raises(TypeError):
            codec.decode(invalid)  # type: ignore[arg-type]
        with pytest.raises(TypeError):
            replace(codec, workflow_codec=invalid)  # type: ignore[arg-type]
        with pytest.raises(TypeError):
            replace(codec, quantum_espresso_codec=invalid)  # type: ignore[arg-type]
        with pytest.raises(TypeError):
            replace(codec, quantity_of_interest_codec=invalid)  # type: ignore[arg-type]
