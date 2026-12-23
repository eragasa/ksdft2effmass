r"""Routine software verification of shared immutable JSON serialization.

Evidence profile: routine

The synthetic tests establish strict one-pass closed-value decoding, recursive
immutability, canonical encoding, exact public types, and binary64 conversion failures.
They do not
assign a schema, scientific identity, provenance, units, validation status, or evidence
acceptance to a JSON document.
"""

from dataclasses import FrozenInstanceError

import pytest

import ksdft2effmass.serialization as serialization_package
from ksdft2effmass.serialization.json import (
    ImmutableJsonArray,
    ImmutableJsonCodec,
    ImmutableJsonObject,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]


class TestImmutableJsonContainers:
    """Keep this shared immutable JSON contract together."""

    def test__integration__immutable_json_containers(self) -> None:
        """Evidence ID: SV-SERIALIZATION-IMMUTABLE-JSON-001.

        Requirement: Immutable JSON containers accept only exact immutable recursive
        representations with canonical unique object keys.

        Acceptance: Valid nested values are frozen and slotted; mutable/subtyped
        containers, unordered or duplicate keys, unsupported values, and nonfinite
        floats fail closed.
        """
        assert ImmutableJsonCodec.__module__ == (
            "ksdft2effmass.serialization.json.immutable"
        )
        assert not hasattr(serialization_package, "ImmutableJsonCodec")
        nested = ImmutableJsonObject(
            (
                ("array", ImmutableJsonArray((None, False, 3, 1.25, "value"))),
                ("object", ImmutableJsonObject((("key", "value"),))),
            )
        )
        assert nested.field("array") == ImmutableJsonArray(
            (None, False, 3, 1.25, "value")
        )
        with pytest.raises(FrozenInstanceError):
            nested.fields = ()  # type: ignore[misc]
        with pytest.raises((AttributeError, TypeError)):
            nested.extra = "forbidden"  # type: ignore[attr-defined]

        class TupleSubclass(tuple[object, ...]):
            """Provide a tuple subtype outside the exact container contract."""

        with pytest.raises(TypeError, match="values must be an exact tuple"):
            ImmutableJsonArray(TupleSubclass())  # type: ignore[arg-type]
        with pytest.raises(TypeError, match="fields must be an exact tuple"):
            ImmutableJsonObject(TupleSubclass())  # type: ignore[arg-type]
        with pytest.raises(TypeError, match="exact key-value tuple"):
            ImmutableJsonObject((("key", "value"), ["other", 2]))  # type: ignore[arg-type]
        with pytest.raises(ValueError, match="unique and lexically ordered"):
            ImmutableJsonObject((("z", 1), ("a", 2)))
        with pytest.raises(ValueError, match="unique and lexically ordered"):
            ImmutableJsonObject((("a", 1), ("a", 2)))
        with pytest.raises(TypeError, match="immutable JSON value"):
            ImmutableJsonArray(([],))  # type: ignore[arg-type]
        with pytest.raises(ValueError, match="must be finite"):
            ImmutableJsonArray((float("inf"),))
