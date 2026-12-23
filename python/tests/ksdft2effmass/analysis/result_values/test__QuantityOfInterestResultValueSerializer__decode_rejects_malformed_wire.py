"""Software verification of QuantityOfInterestResultValueSerializer.

Evidence profile: claim_bearing

Scope: decode rejects malformed wire.
"""

import pytest

from ksdft2effmass.analysis import (
    QuantityOfInterestResultValueSerializer,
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
        "old,new",
        [
            pytest.param(b'"-0x0.0p+0"', b'"nan"', id="nonfinite_float"),
            pytest.param(b'"-0x0.0p+0"', b"0", id="untagged_integer"),
            pytest.param(b'"-0x0.0p+0"', b"true", id="boolean_float"),
            pytest.param(b'"-0x0.0p+0"', b'"-0x0p+0"', id="noncanonical_hex"),
            pytest.param(
                b'"unit":"synthetic-unit"',
                b'"unit":"synthetic-unit","extra":null',
                id="extra_field",
            ),
            pytest.param(
                b'"unit":"synthetic-unit"',
                b'"unit":"synthetic-unit","unit":"synthetic-unit"',
                id="duplicate_member",
            ),
            pytest.param(
                b'"unit":"synthetic-unit"', b'"unit":null', id="wrong_field_type"
            ),
            pytest.param(
                b'"QuantityOfInterestStateSpaceIdentity"',
                b'"QuantityOfInterestSubjectIdentity"',
                id="wrong_nominal_tag",
            ),
            pytest.param(b'"second"', b'"first"', id="duplicate_requirements"),
        ],
    )
    def test__QuantityOfInterestResultValueSerializer__decode_rejects_malformed_wire(
        self, old: bytes, new: bytes
    ) -> None:
        """Evidence ID: SV-QOI-CODEC-004

        Requirement: A matching digest cannot legitimize malformed known content.

        Method: Mutate one literal fixture member and update envelope byte binding.

        Oracle: Explicit known-wire grammar and owning constructor invariants.

        Acceptance: Corrupt outcome has failure evidence and no concrete value.

        Interpretation: Digest-valid bytes still require canonical domain closure.

        Limitations: Cases establish only the named deterministic wire partitions.
        """
        result = QuantityOfInterestResultValueSerializer().decode(
            make_envelope(fixture_bytes().replace(old, new))
        )
        assert result.status == "corrupt"
        assert result.value is None
        assert result.failure is not None
