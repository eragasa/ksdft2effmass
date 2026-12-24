"""Test-only NumPy backend for a supplied frozen-window score."""

from sys import byteorder
from typing import final

import numpy as np
from projectkoios.operators.reduction.outer_window.selection import (
    AbstractOuterWindowEigensolver,
    OuterWindowEigenpairs,
)


@final
class NumPyOuterWindowEigensolver(AbstractOuterWindowEigensolver):
    """Adapt one NumPy Hermitian eigensolve in the supplied window basis.

    The owner supplies a finite square Hermitian score in immutable rows.
    Materialize it as native complex128 and call ``eigh`` using its lower
    triangle. Preserve returned eigenvalue-column correspondence and order.
    Accept only a binary64 real spectrum and complex128 eigenvectors of the
    stated extent. Copy their indexed values into immutable Python tuples
    without rounding to another dtype or reordering; NumPy storage order is
    not part of the owner's result contract. Backend failure propagates.
    """

    __slots__ = ()

    def diagonalize(
        self, compressed_score: tuple[tuple[complex, ...], ...], /
    ) -> OuterWindowEigenpairs:
        if byteorder != "little":
            raise ValueError("this experiment adapter requires a little-endian host")
        width = len(compressed_score)
        matrix = np.array(compressed_score, dtype=np.complex128, order="C")
        eigenvalues, vectors = np.linalg.eigh(matrix, UPLO="L")
        if eigenvalues.dtype.str != "<f8" or eigenvalues.shape != (width,):
            raise ValueError("unexpected Hermitian eigenvalue dtype or extent")
        if vectors.dtype.str != "<c16" or vectors.shape != (width, width):
            raise ValueError("unexpected Hermitian eigenvector dtype or extent")
        return OuterWindowEigenpairs(
            tuple(float(value) for value in eigenvalues),
            tuple(tuple(complex(value) for value in row) for row in vectors),
        )
