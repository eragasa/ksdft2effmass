r"""Routine software verification of shared immutable JSON serialization.

Evidence profile: routine

The synthetic tests establish strict one-pass closed-value decoding, recursive
immutability, canonical encoding, exact public types, and binary64 conversion failures.
They do not
assign a schema, scientific identity, provenance, units, validation status, or evidence
acceptance to a JSON document.
"""

import pytest

from ksdft2effmass.serialization.json import ImmutableJsonCodec, StrictJsonDecoder

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = ImmutableJsonCodec


class TestImmutableJsonBinary64Boundary:
    """Keep this shared immutable JSON contract together."""

    def test__integration__immutable_json_binary64_boundary(self) -> None:
        """Evidence ID: SV-SERIALIZATION-IMMUTABLE-JSON-004.

        Requirement: Generic JSON integers remain exact until an explicit binary64
        conversion, which must fail closed outside binary64 range.

        Acceptance: The immutable tree retains an arbitrarily large integer exactly,
        while the explicit real adapter raises ``OverflowError``.
        """
        huge = 10**400
        root = SUT().deserialize(f'{{"huge":{huge}}}'.encode())

        assert root.field("huge") == huge
        with pytest.raises(OverflowError):
            StrictJsonDecoder.real(huge, "huge")
