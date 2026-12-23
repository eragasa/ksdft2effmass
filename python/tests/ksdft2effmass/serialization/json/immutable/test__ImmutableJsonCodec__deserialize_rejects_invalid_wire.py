r"""Routine software verification of shared immutable JSON serialization.

Evidence profile: routine

The synthetic tests establish strict one-pass closed-value decoding, recursive
immutability, canonical encoding, exact public types, and binary64 conversion failures.
They do not
assign a schema, scientific identity, provenance, units, validation status, or evidence
acceptance to a JSON document.
"""

import pytest

from ksdft2effmass.serialization.json import ImmutableJsonCodec

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = ImmutableJsonCodec


class TestImmutableJsonCodec:
    """Own routine evidence for the shared immutable JSON boundary."""

    def test__ImmutableJsonCodec__deserialize_rejects_invalid_wire(self) -> None:
        """Evidence ID: SV-SERIALIZATION-IMMUTABLE-JSON-002.

        Requirement: Wire decoding must preserve strict JSON boundaries before immutable
        adaptation.

        Acceptance: Duplicate keys, nonfinite extensions, malformed UTF-8, non-object
        roots, and bytes subtypes are rejected.
        """
        codec = SUT()
        assert not hasattr(codec, "decoder")

        class BytesSubclass(bytes):
            """Provide a bytes subtype outside the exact wire contract."""

        with pytest.raises(TypeError, match="payload must be bytes"):
            codec.deserialize(BytesSubclass(b"{}"))
        with pytest.raises(ValueError, match="duplicate JSON key"):
            codec.deserialize(b'{"a":1,"a":2}')
        with pytest.raises(ValueError, match="non-finite JSON constant"):
            codec.deserialize(b'{"value":NaN}')
        with pytest.raises(ValueError, match="strict UTF-8 JSON"):
            codec.deserialize(b"\xff")
        with pytest.raises(TypeError, match="root must be a JSON object"):
            codec.deserialize(b"[]")
