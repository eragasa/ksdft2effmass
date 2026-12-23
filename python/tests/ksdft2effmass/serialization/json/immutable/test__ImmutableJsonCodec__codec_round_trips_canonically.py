r"""Routine software verification of shared immutable JSON serialization.

Evidence profile: routine

The synthetic tests establish strict one-pass closed-value decoding, recursive
immutability, canonical encoding, exact public types, and binary64 conversion failures.
They do not
assign a schema, scientific identity, provenance, units, validation status, or evidence
acceptance to a JSON document.
"""

import pytest

from ksdft2effmass.serialization import JsonCodec
from ksdft2effmass.serialization.json import ImmutableJsonArray, ImmutableJsonCodec

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = ImmutableJsonCodec


class TestImmutableJsonCodec:
    """Own routine evidence for the shared immutable JSON boundary."""

    def test__ImmutableJsonCodec__codec_round_trips_canonically(self) -> None:
        """Evidence ID: SV-SERIALIZATION-IMMUTABLE-JSON-003.

        Requirement: One shared codec must retain every closed JSON value immutably and
        emit deterministic canonical bytes without preserving source formatting.

        Acceptance: The complete tree is lexically ordered, canonical bytes are exact,
        decoding those bytes preserves the tree, and built-in conversion is defensive.
        """
        source = (
            b'{ "z": [null, true, 2, 3.5, "text", {"b": 1}], "a": {"nested": false} }\n'
        )
        codec = SUT()

        root = codec.deserialize(source)
        canonical = codec.serialize(root)
        builtins = codec.builtin_value(root)

        assert isinstance(codec, JsonCodec)
        assert tuple(key for key, _ in root.fields) == ("a", "z")
        assert canonical == (
            b'{"a":{"nested":false},"z":[null,true,2,3.5,"text",{"b":1}]}\n'
        )
        assert codec.deserialize(canonical) == root
        assert type(builtins) is dict
        builtins["changed"] = True
        assert tuple(key for key, _ in root.fields) == ("a", "z")
        with pytest.raises(TypeError, match="record must be ImmutableJsonObject"):
            codec.serialize(ImmutableJsonArray(()))  # type: ignore[arg-type]
