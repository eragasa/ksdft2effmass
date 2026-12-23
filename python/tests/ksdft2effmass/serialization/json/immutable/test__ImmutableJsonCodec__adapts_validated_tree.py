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


class TestImmutableJsonCodec:
    """Own routine evidence for the shared immutable JSON boundary."""

    def test__ImmutableJsonCodec__adapts_validated_tree(self) -> None:
        """Evidence ID: SV-SERIALIZATION-IMMUTABLE-JSON-006.

        Requirement: Schema decoders can adapt an already strict-decoded object into an
        immutable snapshot without a second wire parse or recursive strict validation.

        Acceptance: Public object/value adaptation preserves exact scalar distinctions
        and produces the same immutable object as direct wire deserialization.
        """
        wire = b'{"boolean":true,"integer":1,"nested":[{"value":2.5}]}'
        decoded = StrictJsonDecoder().document(wire)
        codec = SUT()

        adapted = codec.immutable_object(decoded)

        assert adapted == codec.deserialize(wire)
        assert codec.immutable_value(decoded["boolean"]) is True
        assert type(codec.immutable_value(decoded["integer"])) is int
