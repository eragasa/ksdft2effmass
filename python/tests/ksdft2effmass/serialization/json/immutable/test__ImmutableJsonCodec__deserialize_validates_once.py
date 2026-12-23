r"""Routine software verification of shared immutable JSON serialization.

Evidence profile: routine

The synthetic tests establish strict one-pass closed-value decoding, recursive
immutability, canonical encoding, exact public types, and binary64 conversion failures.
They do not
assign a schema, scientific identity, provenance, units, validation status, or evidence
acceptance to a JSON document.
"""

import pytest

from ksdft2effmass.serialization.json import (
    ImmutableJsonCodec,
    ImmutableJsonObject,
    JsonValue,
    StrictJsonDecoder,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = ImmutableJsonCodec


class TestImmutableJsonCodec:
    """Own routine evidence for the shared immutable JSON boundary."""

    def test__ImmutableJsonCodec__deserialize_validates_once(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Evidence ID: SV-SERIALIZATION-IMMUTABLE-JSON-005.

        Requirement: Immutable adaptation must consume the already validated JSON tree
        without recursively revalidating every nested subtree.

        Acceptance: A deeply nested object causes exactly one top-level strict mapping
        validation before immutable adaptation.
        """
        mapping_calls = 0
        original_mapping = StrictJsonDecoder.mapping

        def counting_mapping(
            decoder: StrictJsonDecoder, value: object, name: str
        ) -> dict[str, JsonValue]:
            nonlocal mapping_calls
            mapping_calls += 1
            return original_mapping(decoder, value, name)

        monkeypatch.setattr(StrictJsonDecoder, "mapping", counting_mapping)
        depth = 40
        wire = b'{"nested":' * depth + b"0" + b"}" * depth

        root = SUT().deserialize(wire)

        assert type(root) is ImmutableJsonObject
        assert mapping_calls == 1
