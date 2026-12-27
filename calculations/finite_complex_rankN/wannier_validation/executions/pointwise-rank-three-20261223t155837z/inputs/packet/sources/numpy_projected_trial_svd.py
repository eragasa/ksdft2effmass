"""Local experiment adapter; importing this module does not run an SVD."""

from sys import byteorder
from typing import final

import numpy as np
from numpy.typing import NDArray
from projectkoios.operators.reduction.projected_trial.initialization import (
    AbstractProjectedTrialSVD,
    ProjectedTrialMatrix,
    ProjectedTrialSingularFactors,
)


@final
class NumPyProjectedTrialSVD(AbstractProjectedTrialSVD):
    """Adapt one thin NumPy SVD without changing the returned factor order.

    The owner supplies a finite, rectangular overlap of built-in complex
    scalars. Materialize these binary64 pairs as native complex128 inputs.
    Copy the resulting factor bytes only from matching little-endian C-order
    arrays; reject unsupported output instead of converting or relayouting it.
    This adapter does not see or alter the initialized frame returned by the
    owner. Backend exceptions propagate without fallback.
    """

    __slots__ = ()

    def factorize(
        self, overlap: tuple[tuple[complex, ...], ...], /
    ) -> ProjectedTrialSingularFactors:
        if byteorder != "little":
            raise ValueError("the capture adapter requires a little-endian host")
        width = len(overlap)
        rank = len(overlap[0])
        matrix = np.array(overlap, dtype=np.complex128, order="C")
        left, singular_values, right_adjoint = np.linalg.svd(
            matrix, full_matrices=False, compute_uv=True, hermitian=False
        )
        if (
            singular_values.dtype.str != "<f8"
            or singular_values.shape != (rank,)
            or singular_values.strides != (8,)
            or not singular_values.flags.c_contiguous
        ):
            raise ValueError("unsupported singular-value layout")
        return ProjectedTrialSingularFactors(
            left=self._snapshot(left, width, rank),
            singular_values=tuple(float(value) for value in singular_values),
            right_adjoint=self._snapshot(right_adjoint, rank, rank),
        )

    @staticmethod
    def _snapshot(
        factors: NDArray[np.complex128], rows: int, columns: int, /
    ) -> ProjectedTrialMatrix:
        if (
            factors.dtype.str != "<c16"
            or factors.shape != (rows, columns)
            or factors.strides != (columns * 16, 16)
            or not factors.flags.c_contiguous
        ):
            raise ValueError("unsupported complex SVD factor layout")
        return ProjectedTrialMatrix(rows, columns, factors.tobytes(order="C"))
