"""Numerical payload conversion without knowledge of KSD type tags or units."""

from __future__ import annotations

import numpy as np
from scipy import sparse  # type: ignore[import-untyped]

from ._json_values import JsonValue


class NumericalValuePayloadCodec:
    """Convert fixed-width NumPy values and SciPy CSR components.

    Dense components carry the NumPy dtype string and optional shape. Complex
    components retain separate real and imaginary data, including signed zeros.
    Integer reconstruction rejects out-of-range values rather than wrapping.
    """

    __slots__ = ()

    @classmethod
    def scalar_components(cls, value: np.generic) -> tuple[str, JsonValue]:
        """Return the dtype and built-in data of one finite NumPy scalar."""
        cls._validate_dtype(value.dtype)
        if value.dtype.kind == "c":
            represented = complex(value)
            if not np.isfinite(represented.real) or not np.isfinite(represented.imag):
                raise ValueError("complex NumPy scalar must be finite")
            data: JsonValue = {
                "real": represented.real,
                "imaginary": represented.imag,
            }
        elif value.dtype.kind == "f":
            represented_float = float(value)
            if not np.isfinite(represented_float):
                raise ValueError("floating NumPy scalar must be finite")
            data = represented_float
        else:
            data = int(value)
        return value.dtype.str, data

    @classmethod
    def array_components(
        cls, value: np.ndarray
    ) -> tuple[str, tuple[int, ...], JsonValue]:
        """Return the dtype, shape, and built-in data of one dense array."""
        cls._validate_dtype(value.dtype)
        if value.dtype.kind == "c":
            if not np.all(np.isfinite(value.real)) or not np.all(
                np.isfinite(value.imag)
            ):
                raise ValueError("complex NumPy array must be finite")
            data: JsonValue = {
                "real": value.real.tolist(),
                "imaginary": value.imag.tolist(),
            }
        else:
            if value.dtype.kind == "f" and not np.all(np.isfinite(value)):
                raise ValueError("floating NumPy array must be finite")
            data = value.tolist()
        return value.dtype.str, tuple(int(dimension) for dimension in value.shape), data

    @staticmethod
    def csr_components(
        value: sparse.spmatrix | sparse.sparray,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray, tuple[int, int]]:
        """Return canonical CSR components for a two-dimensional sparse input."""
        if value.dtype.kind not in "iufc":
            raise TypeError(
                "sparse matrix must contain numeric data excluding booleans"
            )
        if value.ndim != 2:
            raise ValueError("sparse inputs must be two-dimensional")
        canonical = sparse.csr_array(value, copy=True)
        canonical.sum_duplicates()
        canonical.eliminate_zeros()
        canonical.sort_indices()
        return (
            np.asarray(canonical.data),
            np.asarray(canonical.indices),
            np.asarray(canonical.indptr),
            (int(canonical.shape[0]), int(canonical.shape[1])),
        )

    @classmethod
    def reconstruct_scalar(
        cls, *, dtype_metadata: JsonValue, data: JsonValue
    ) -> np.generic:
        """Reconstruct a scalar from its declared dtype and numerical data."""
        dtype = cls._dtype(dtype_metadata)
        if dtype.kind == "c":
            if not isinstance(data, dict) or set(data) != {"real", "imaginary"}:
                raise TypeError("complex scalar data must contain real and imaginary")
            real = data["real"]
            imaginary = data["imaginary"]
            if type(real) not in (int, float) or type(imaginary) not in (int, float):
                raise TypeError("complex scalar components must be JSON numbers")
            if isinstance(real, int) and type(real) is int:
                real_number: int | float = real
            elif isinstance(real, float) and type(real) is float:
                real_number = real
            else:
                raise TypeError("complex scalar real part must be a JSON number")
            if isinstance(imaginary, int) and type(imaginary) is int:
                imaginary_number: int | float = imaginary
            elif isinstance(imaginary, float) and type(imaginary) is float:
                imaginary_number = imaginary
            else:
                raise TypeError("complex scalar imaginary part must be a JSON number")
            represented_array = np.empty((), dtype=dtype)
            represented_array.real[...] = real_number
            represented_array.imag[...] = imaginary_number
            represented: int | float | complex = represented_array.item()
        else:
            if isinstance(data, int) and type(data) is int:
                represented = data
            elif isinstance(data, float) and type(data) is float:
                represented = data
            else:
                raise TypeError("real scalar data must be a JSON number")
            if dtype.kind in "iu":
                if type(represented) is not int:
                    raise TypeError("integer scalar data must be a JSON integer")
                cls._validate_integer(represented, dtype)
        result = np.asarray(represented, dtype=dtype)[()]
        if not isinstance(result, np.generic):
            raise TypeError("decoded scalar did not produce a NumPy scalar")
        if dtype.kind in "fc" and not np.isfinite(result):
            raise ValueError("decoded NumPy scalar must be finite")
        return result

    @classmethod
    def reconstruct_array(
        cls, *, dtype_metadata: JsonValue, shape_metadata: JsonValue, data: JsonValue
    ) -> np.ndarray:
        """Reconstruct a dense array from its declared dtype, shape, and data."""
        dtype = cls._dtype(dtype_metadata)
        shape = cls._shape(shape_metadata)
        if dtype.kind == "c":
            if not isinstance(data, dict) or set(data) != {"real", "imaginary"}:
                raise TypeError("complex array data must contain real and imaginary")
            cls._validate_real_array_data(data["real"])
            cls._validate_real_array_data(data["imaginary"])
            real = np.asarray(data["real"], dtype=np.float64)
            imaginary = np.asarray(data["imaginary"], dtype=np.float64)
            if real.size == 0 and 0 in shape:
                real = real.reshape(shape)
            if imaginary.size == 0 and 0 in shape:
                imaginary = imaginary.reshape(shape)
            if real.shape != shape or imaginary.shape != shape:
                raise ValueError("complex array component shapes must match metadata")
            result = np.empty(shape, dtype=dtype)
            result.real[...] = real
            result.imag[...] = imaginary
        else:
            if dtype.kind in "iu":
                cls._validate_integer_array_data(data, dtype)
            else:
                cls._validate_real_array_data(data)
            result = np.asarray(data, dtype=dtype)
            if result.size == 0 and 0 in shape:
                result = result.reshape(shape)
            if result.shape != shape:
                raise ValueError("array shape must match metadata")
        if dtype.kind in "fc" and not np.all(np.isfinite(result)):
            raise ValueError("decoded NumPy array must be finite")
        return result

    @staticmethod
    def reconstruct_csr(
        *,
        data: np.ndarray | None,
        indices: np.ndarray | None,
        indptr: np.ndarray | None,
        shape: tuple[int, int] | None,
    ) -> sparse.csr_array:
        """Check decoded numerical components and reconstruct one CSR array.

        ``None`` denotes a component that did not decode to the required type.
        """
        if data is None:
            raise TypeError("CSR data must decode to numpy.ndarray")
        if indices is None or indptr is None:
            raise TypeError("CSR indices must decode to numpy.ndarray")
        if indices.dtype.kind not in "iu" or indptr.dtype.kind not in "iu":
            raise TypeError("CSR indices must use integer NumPy dtypes")
        if data.ndim != 1 or indices.ndim != 1 or indptr.ndim != 1:
            raise ValueError("CSR data, indices, and row offsets must be vectors")
        if shape is None:
            raise TypeError("CSR shape must decode to an integer pair")
        result = sparse.csr_array((data, indices, indptr), shape=shape)
        result.check_format(full_check=True)
        return result

    @classmethod
    def _dtype(cls, value: JsonValue) -> np.dtype[np.generic]:
        if type(value) is not str:
            raise TypeError("NumPy dtype metadata must be a string")
        dtype = np.dtype(value)
        cls._validate_dtype(dtype)
        return dtype

    @staticmethod
    def _validate_dtype(dtype: np.dtype[np.generic]) -> None:
        supported_item_sizes = {
            "i": frozenset({1, 2, 4, 8}),
            "u": frozenset({1, 2, 4, 8}),
            "f": frozenset({2, 4, 8}),
            "c": frozenset({8, 16}),
        }
        item_sizes = supported_item_sizes.get(dtype.kind)
        if item_sizes is None or dtype.itemsize not in item_sizes:
            raise TypeError(
                "NumPy dtype must be a fixed-width integer, binary float, or "
                "binary complex type excluding booleans"
            )

    @staticmethod
    def _validate_integer(value: int, dtype: np.dtype[np.generic]) -> None:
        bits = 8 * dtype.itemsize
        if dtype.kind == "u":
            minimum = 0
            maximum = (1 << bits) - 1
        else:
            minimum = -(1 << (bits - 1))
            maximum = (1 << (bits - 1)) - 1
        if value < minimum or value > maximum:
            raise OverflowError("integer JSON value exceeds the declared NumPy dtype")

    @classmethod
    def _validate_integer_array_data(
        cls, value: JsonValue, dtype: np.dtype[np.generic]
    ) -> None:
        if isinstance(value, list):
            for item in value:
                cls._validate_integer_array_data(item, dtype)
            return
        if type(value) is not int:
            raise TypeError("integer NumPy array data must contain JSON integers")
        cls._validate_integer(value, dtype)

    @classmethod
    def _validate_real_array_data(cls, value: JsonValue) -> None:
        if isinstance(value, list):
            for item in value:
                cls._validate_real_array_data(item)
            return
        number: int | float
        if isinstance(value, int) and type(value) is int:
            number = value
        elif isinstance(value, float) and type(value) is float:
            number = value
        else:
            raise TypeError("floating NumPy array data must contain JSON numbers")
        if not np.isfinite(number):
            raise ValueError("floating NumPy array data must be finite")

    @staticmethod
    def _shape(value: JsonValue) -> tuple[int, ...]:
        if not isinstance(value, list) or not all(
            type(dimension) is int and dimension >= 0 for dimension in value
        ):
            raise TypeError("NumPy shape metadata must be nonnegative integers")
        dimensions: list[int] = []
        for dimension in value:
            if not isinstance(dimension, int) or type(dimension) is not int:
                raise TypeError("NumPy shape dimensions must be built-in integers")
            dimensions.append(dimension)
        return tuple(dimensions)
