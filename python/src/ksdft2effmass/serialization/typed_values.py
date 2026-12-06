"""Generic reversible conversion between typed scientific values and JSON values."""

from __future__ import annotations

import json
from collections.abc import Mapping
from enum import Enum
from types import MappingProxyType
from typing import Protocol, runtime_checkable

import numpy as np
from projectkoios.physkit.linalg.matrix.norm import MatrixNormEnum
from projectkoios.physkit.numerics.typing.scipy.sparse import SparseMatrix
from projectkoios.physkit.units import (
    ComplexMatrixQuantity,
    ComplexSparseMatrixQuantity,
    ComplexVectorQuantity,
    MatrixQuantity,
    ModelSystemQuantity,
    ModelSystemUnit,
    PhysicalUnit,
    ScalarQuantity,
    SparseMatrixQuantity,
    Unitless,
    VectorQuantity,
)
from scipy import sparse  # type: ignore[import-untyped]

from ._json_values import JsonScalar as JsonScalar
from ._json_values import JsonValue as JsonValue
from ._numerical_values import NumericalValuePayloadCodec


@runtime_checkable
class DictionaryRecord(Protocol):
    """Expose one record as a rich typed mapping."""

    def to_dict(self) -> Mapping[str, SerializableValue]:
        """Return the record's typed mapping without JSON normalization.

        Returns
        -------
        Mapping[str, SerializableValue]
            Domain-owned values retaining arrays, quantities, enums, and records.
        """
        ...


type SerializableScalar = None | bool | int | float | str | np.generic | Enum
type SerializableValue = (
    SerializableScalar
    | np.ndarray
    | SparseMatrix
    | ModelSystemUnit
    | ModelSystemQuantity
    | DictionaryRecord
    | list[SerializableValue]
    | tuple[SerializableValue, ...]
    | Mapping[str, SerializableValue]
)

_tag = "__ksd_type__"
_default_enum_registry: Mapping[str, type[Enum]] = MappingProxyType(
    {"matrix_norm": MatrixNormEnum}
)


class TypedJsonValueCodec:
    """Recursively encode and decode the closed scientific value inventory.

    NumPy support is limited to fixed-width integer, binary floating-point, and
    binary complex dtypes through 64-bit real components. Integer decoding rejects
    out-of-range JSON values rather than wrapping them. Serialization converts
    two-dimensional SciPy sparse inputs to canonical CSR without modifying them.
    """

    __slots__ = ("_enum_ids", "_enum_types")

    def __init__(
        self,
        enum_registry: Mapping[str, type[Enum]] | None = None,
    ) -> None:
        """Construct a codec with an explicit closed enum registry.

        Parameters
        ----------
        enum_registry
            Additional stable identifiers mapped to exact enum classes. The default
            registry contains the canonical PhysKit matrix-norm enum.

        Raises
        ------
        TypeError
            The registry, an identifier, or an enum class has the wrong type.
        ValueError
            An identifier or enum class is registered more than once.
        """
        registered = dict(_default_enum_registry)
        if enum_registry is not None:
            if not isinstance(enum_registry, Mapping):
                raise TypeError("enum_registry must be a mapping or None")
            for identifier, enum_type in enum_registry.items():
                if type(identifier) is not str or not identifier:
                    raise TypeError(
                        "enum registry identifiers must be nonempty strings"
                    )
                if not isinstance(enum_type, type) or not issubclass(enum_type, Enum):
                    raise TypeError("enum registry values must be Enum types")
                if identifier in registered and registered[identifier] is not enum_type:
                    raise ValueError("enum registry identifiers must be unique")
                registered[identifier] = enum_type
        if len(set(registered.values())) != len(registered):
            raise ValueError("each registered Enum type must have one identifier")
        self._enum_types = MappingProxyType(registered)
        self._enum_ids = MappingProxyType(
            {enum_type: identifier for identifier, enum_type in registered.items()}
        )

    def serialize_bytes(self, value: SerializableValue) -> bytes:
        """Serialize one supported scientific value to canonical JSON bytes.

        Parameters
        ----------
        value
            Value from the closed ``SerializableValue`` inventory.

        Returns
        -------
        bytes
            Sorted, indented UTF-8 JSON with a terminal newline.

        Raises
        ------
        TypeError
            The value type, mapping key, array dtype, or enum type is unsupported.
        ValueError
            The value is nonfinite, malformed, out of range, or uses reserved
            metadata.
        """
        json_value = self.serialize(value)
        return (
            json.dumps(
                json_value,
                allow_nan=False,
                indent=2,
                sort_keys=True,
            )
            + "\n"
        ).encode("utf-8")

    def deserialize_bytes(self, wire: bytes) -> SerializableValue:
        """Reconstruct one typed scientific value from UTF-8 JSON bytes.

        Parameters
        ----------
        wire
            JSON bytes governed by this codec's closed type registry.

        Returns
        -------
        SerializableValue
            Reconstructed scalar, array, sparse value, quantity, enum, tuple, list,
            mapping, or nested record mapping.

        Raises
        ------
        TypeError
            ``wire`` or decoded metadata has the wrong type.
        ValueError
            JSON contains duplicate keys, nonstandard numeric constants, unknown
            tags, overflow, or malformed typed data.
        """
        if type(wire) is not bytes:
            raise TypeError("wire must be built-in bytes")

        def reject_constant(value: str) -> JsonValue:
            raise ValueError(f"nonstandard JSON numeric constant is forbidden: {value}")

        def reject_duplicate_keys(
            pairs: list[tuple[str, JsonValue]],
        ) -> dict[str, JsonValue]:
            result: dict[str, JsonValue] = {}
            for key, value in pairs:
                if key in result:
                    raise ValueError(f"duplicate JSON object key is forbidden: {key}")
                result[key] = value
            return result

        json_value: JsonValue = json.loads(
            wire.decode("utf-8"),
            object_pairs_hook=reject_duplicate_keys,
            parse_constant=reject_constant,
        )
        return self.deserialize(json_value)

    def serialize(self, value: SerializableValue) -> JsonValue:
        """Normalize one typed scientific value to a reversible JSON value.

        Parameters
        ----------
        value
            Supported typed value. NumPy and sparse values retain explicit dtype,
            shape, and representation metadata.

        Returns
        -------
        JsonValue
            JSON-native scalar, list, or mapping with explicit type tags where
            reconstruction requires them.

        Raises
        ------
        TypeError
            The input lies outside the closed serializable inventory.
        ValueError
            The value violates finiteness, range, key, or structural requirements.
        """
        if value is None:
            return None
        if isinstance(value, bool) and type(value) is bool:
            return value
        if isinstance(value, int) and type(value) is int:
            return value
        if isinstance(value, str) and type(value) is str:
            return value
        if isinstance(value, float) and type(value) is float:
            if not np.isfinite(value):
                raise ValueError("floating values must be finite")
            return value
        if isinstance(value, Enum):
            identifier = self._enum_ids.get(type(value))
            if identifier is None:
                raise TypeError("enum type is not present in the closed registry")
            return {
                _tag: "enum",
                "enum_type": identifier,
                "member": value.name,
            }
        if isinstance(value, np.generic):
            dtype, data = NumericalValuePayloadCodec.scalar_components(value)
            return {_tag: "numpy_scalar", "dtype": dtype, "data": data}
        if isinstance(value, np.ndarray):
            dtype, shape, data = NumericalValuePayloadCodec.array_components(value)
            return {
                _tag: "numpy_array",
                "dtype": dtype,
                "shape": [*shape],
                "data": data,
            }
        if isinstance(value, sparse.spmatrix | sparse.sparray):
            csr_data, indices, indptr, csr_shape = (
                NumericalValuePayloadCodec.csr_components(value)
            )
            return {
                _tag: "scipy_csr_array",
                "data": self.serialize(csr_data),
                "indices": self.serialize(indices),
                "indptr": self.serialize(indptr),
                "shape": self.serialize(csr_shape),
            }
        if isinstance(value, Unitless):
            return {_tag: "unitless"}
        if isinstance(value, PhysicalUnit):
            return {_tag: "physical_unit", "expression": value.expression}
        if isinstance(value, ScalarQuantity):
            return {
                _tag: "scalar_quantity",
                "magnitude": self.serialize(value.magnitude),
                "unit": self.serialize(value.unit),
            }
        if isinstance(value, VectorQuantity):
            return {
                _tag: "vector_quantity",
                "magnitude": self.serialize(value.magnitude),
                "unit": self.serialize(value.unit),
            }
        if isinstance(value, ComplexVectorQuantity):
            return {
                _tag: "complex_vector_quantity",
                "magnitude": self.serialize(value.magnitude),
                "unit": self.serialize(value.unit),
            }
        if isinstance(value, MatrixQuantity):
            return {
                _tag: "matrix_quantity",
                "magnitude": self.serialize(value.magnitude),
                "unit": self.serialize(value.unit),
            }
        if isinstance(value, ComplexMatrixQuantity):
            return {
                _tag: "complex_matrix_quantity",
                "magnitude": self.serialize(value.magnitude),
                "unit": self.serialize(value.unit),
            }
        if isinstance(value, SparseMatrixQuantity):
            return {
                _tag: "sparse_matrix_quantity",
                "data": self.serialize(value.data),
                "column_indices": self.serialize(value.column_indices),
                "row_offsets": self.serialize(value.row_offsets),
                "shape": self.serialize(value.shape),
                "unit": self.serialize(value.unit),
            }
        if isinstance(value, ComplexSparseMatrixQuantity):
            return {
                _tag: "complex_sparse_matrix_quantity",
                "data": self.serialize(value.data),
                "column_indices": self.serialize(value.column_indices),
                "row_offsets": self.serialize(value.row_offsets),
                "shape": self.serialize(value.shape),
                "unit": self.serialize(value.unit),
            }
        if isinstance(value, DictionaryRecord):
            return self.serialize(value.to_dict())
        if isinstance(value, tuple):
            return {
                _tag: "tuple",
                "items": [self.serialize(item) for item in value],
            }
        if isinstance(value, list):
            return [self.serialize(item) for item in value]
        if isinstance(value, Mapping):
            if not all(type(key) is str for key in value):
                raise TypeError("mapping keys must be built-in strings")
            if _tag in value:
                raise ValueError(f"mapping key {_tag!r} is reserved")
            return {key: self.serialize(item) for key, item in value.items()}
        raise TypeError(f"unsupported serializable value: {type(value).__qualname__}")

    def deserialize(self, value: JsonValue) -> SerializableValue:
        """Reconstruct a typed scientific value from normalized JSON data.

        Parameters
        ----------
        value
            JSON-native value containing codec-owned type metadata.

        Returns
        -------
        SerializableValue
            Reconstructed typed value. Standalone NumPy arrays and SciPy CSR
            arrays have writable buffers; PhysKit quantities retain their own
            storage contracts.

        Raises
        ------
        TypeError
            JSON metadata or reconstructed content has the wrong type.
        ValueError
            Tags, dimensions, dtypes, indices, units, enum members, or numeric ranges
            violate the closed contract.
        """
        if value is None or type(value) in (bool, int, str):
            return value
        if type(value) is float:
            if not np.isfinite(value):
                raise ValueError("floating values must be finite")
            return value
        if isinstance(value, list):
            return [self.deserialize(item) for item in value]
        if not isinstance(value, dict):
            raise TypeError("value must belong to the JsonValue inventory")
        tag = value.get(_tag)
        if tag is None:
            return {key: self.deserialize(item) for key, item in value.items()}
        if type(tag) is not str:
            raise TypeError("typed JSON tags must be built-in strings")
        if tag == "enum":
            self._require_keys(value, {_tag, "enum_type", "member"})
            enum_identifier = value["enum_type"]
            member = value["member"]
            if type(enum_identifier) is not str or type(member) is not str:
                raise TypeError("enum type and member metadata must be strings")
            enum_type = self._enum_types.get(enum_identifier)
            if enum_type is None:
                raise ValueError("enum type is not present in the closed registry")
            enum_value = enum_type.__members__.get(member)
            if enum_value is None:
                raise ValueError("enum member is not defined by its registered type")
            return enum_value
        if tag == "numpy_scalar":
            self._require_keys(value, {_tag, "dtype", "data"})
            return NumericalValuePayloadCodec.reconstruct_scalar(
                dtype_metadata=value["dtype"], data=value["data"]
            )
        if tag == "numpy_array":
            self._require_keys(value, {_tag, "dtype", "shape", "data"})
            return NumericalValuePayloadCodec.reconstruct_array(
                dtype_metadata=value["dtype"],
                shape_metadata=value["shape"],
                data=value["data"],
            )
        if tag == "scipy_csr_array":
            self._require_keys(value, {_tag, "data", "indices", "indptr", "shape"})
            data = self.deserialize(value["data"])
            indices = self.deserialize(value["indices"])
            indptr = self.deserialize(value["indptr"])
            shape = self.deserialize(value["shape"])
            csr_shape = (
                (shape[0], shape[1])
                if isinstance(shape, tuple)
                and len(shape) == 2
                and type(shape[0]) is int
                and type(shape[1]) is int
                else None
            )
            return NumericalValuePayloadCodec.reconstruct_csr(
                data=data if isinstance(data, np.ndarray) else None,
                indices=indices if isinstance(indices, np.ndarray) else None,
                indptr=indptr if isinstance(indptr, np.ndarray) else None,
                shape=csr_shape,
            )
        if tag == "unitless":
            self._require_keys(value, {_tag})
            return Unitless()
        if tag == "physical_unit":
            self._require_keys(value, {_tag, "expression"})
            expression = value["expression"]
            if type(expression) is not str:
                raise TypeError("physical-unit expression must be a string")
            return PhysicalUnit(expression)
        if tag == "tuple":
            self._require_keys(value, {_tag, "items"})
            items = value["items"]
            if not isinstance(items, list):
                raise TypeError("tuple items must be a JSON array")
            return tuple(self.deserialize(item) for item in items)
        if tag in {
            "scalar_quantity",
            "vector_quantity",
            "complex_vector_quantity",
            "matrix_quantity",
            "complex_matrix_quantity",
        }:
            self._require_keys(value, {_tag, "magnitude", "unit"})
            magnitude = self.deserialize(value["magnitude"])
            unit = self.deserialize(value["unit"])
            if not isinstance(unit, PhysicalUnit | Unitless):
                raise TypeError("quantity unit did not decode to a model-system unit")
            if tag == "scalar_quantity":
                if type(magnitude) is not float:
                    raise TypeError("scalar quantity magnitude must decode to float")
                return ScalarQuantity(magnitude, unit)
            if not isinstance(magnitude, np.ndarray):
                raise TypeError("quantity magnitude must decode to numpy.ndarray")
            if tag == "vector_quantity":
                return VectorQuantity(magnitude, unit)
            if tag == "complex_vector_quantity":
                return ComplexVectorQuantity(magnitude, unit)
            if tag == "matrix_quantity":
                return MatrixQuantity(magnitude, unit)
            return ComplexMatrixQuantity(magnitude, unit)
        if tag in {"sparse_matrix_quantity", "complex_sparse_matrix_quantity"}:
            self._require_keys(
                value,
                {
                    _tag,
                    "data",
                    "column_indices",
                    "row_offsets",
                    "shape",
                    "unit",
                },
            )
            data = self.deserialize(value["data"])
            column_indices = self.deserialize(value["column_indices"])
            row_offsets = self.deserialize(value["row_offsets"])
            shape = self.deserialize(value["shape"])
            unit = self.deserialize(value["unit"])
            if not isinstance(data, np.ndarray):
                raise TypeError("sparse quantity data must decode to numpy.ndarray")
            if not isinstance(column_indices, np.ndarray) or not isinstance(
                row_offsets, np.ndarray
            ):
                raise TypeError("sparse quantity indices must decode to arrays")
            if not (
                isinstance(shape, tuple)
                and len(shape) == 2
                and all(type(dimension) is int for dimension in shape)
            ):
                raise TypeError("sparse quantity shape must decode to integer pair")
            if not isinstance(unit, PhysicalUnit | Unitless):
                raise TypeError("sparse quantity unit must decode to a unit")
            if tag == "sparse_matrix_quantity":
                return SparseMatrixQuantity(
                    data=data,
                    column_indices=column_indices,
                    row_offsets=row_offsets,
                    shape=shape,
                    unit=unit,
                )
            return ComplexSparseMatrixQuantity(
                data=data,
                column_indices=column_indices,
                row_offsets=row_offsets,
                shape=shape,
                unit=unit,
            )
        raise ValueError(f"unknown typed JSON tag: {tag}")

    @staticmethod
    def _require_keys(value: dict[str, JsonValue], expected: set[str]) -> None:
        if set(value) != expected:
            raise ValueError("typed JSON object fields do not match its tag")
