"""Synthetic CSD2 method for a scalar diamond little-group operation.

No native parser, USPP projector generation, silicon gate or irrep assignment.
"""

from __future__ import annotations

from cmath import exp
from dataclasses import dataclass
from fractions import Fraction
from math import isfinite, tau

import numpy as np
from numpy.typing import NDArray

from ..point_inventory import DiamondConstructionPointInventory

type MillerIndex = tuple[int, int, int]
type FractionalPoint = tuple[Fraction, Fraction, Fraction]
type ComplexMatrix = NDArray[np.complex128]
type MatrixRows = tuple[tuple[complex, ...], ...]


@dataclass(frozen=True, slots=True, kw_only=True)
class _SymmetryReconstruction:
    """Detached dimensionless coefficients and Frobenius defects for one operation."""

    parent_action: MatrixRows
    trial_action: MatrixRows
    retained_action: MatrixRows
    raw_overlap: MatrixRows
    metric_defect: float
    parent_leakage: float
    trial_leakage: float
    retained_leakage: float
    intertwining_defect: float


class DiamondSymmetryReconstruction:
    """Reconstruct one complex-linear action on synthetic C6-like frames.

    All matrices are dimensionless, finite, two-dimensional complex128 ndarrays.
    Only the geometric operation list is shared with CSD1. Exact rational points
    describe synthetic fibers, never rounded native coordinates. No action is
    inferred from the trial-to-Wannier overlap or fitted to its null direction.
    """

    __slots__ = ()

    def plane_wave_action(
        self,
        *,
        point: FractionalPoint,
        miller_indices: tuple[MillerIndex, ...],
        operation_index: int,
    ) -> tuple[tuple[int, complex], ...]:
        """Return (target row, phase) in source-row order for active g=(R,t).

        Parameters
        ----------
        point
            Three exact Fraction coordinates in the primitive reciprocal basis.
        miller_indices
            Distinct integer triples in coefficient order (built-in int only).
        operation_index
            Built-in int indexing DiamondConstructionPointInventory.operations().

        Returns
        -------
        tuple
            Positive-exponent plane waves transform with the *negative* phase
            of the transformed wavevector. Integer arithmetic and reduction
            modulo one precede conversion to binary64, avoiding phase overflow.

        Raises
        ------
        TypeError, ValueError
            For invalid input, a different fiber or incomplete Miller support.
        """
        if type(operation_index) is not int:
            raise TypeError("operation index must be a built-in integer")
        if (
            type(point) is not tuple
            or len(point) != 3
            or any(type(value) is not Fraction for value in point)
        ):
            raise TypeError("expected a fractional point of three Fractions")
        if type(miller_indices) is not tuple or any(
            type(index) is not tuple
            or len(index) != 3
            or any(type(value) is not int for value in index)
            for index in miller_indices
        ):
            raise TypeError("expected a tuple of integer Miller triples")
        positions = {index: row for row, index in enumerate(miller_indices)}
        if not positions or len(positions) != len(miller_indices):
            raise ValueError("Miller support must be nonempty and unique")
        operations = DiamondConstructionPointInventory.operations()
        if not 0 <= operation_index < len(operations):
            raise ValueError("unknown diamond operation")
        _, _, reciprocal, quarter = operations[operation_index]
        shift = tuple(
            sum(a * b for a, b in zip(row, point, strict=True)) - coord
            for row, coord in zip(reciprocal, point, strict=True)
        )
        if any(value.denominator != 1 for value in shift):
            raise ValueError(
                "operation does not stabilize the point modulo translations"
            )
        action: list[tuple[int, complex]] = []
        for source in miller_indices:
            first, second, third = (
                sum(a * b for a, b in zip(row, source, strict=True)) + wrap.numerator
                for row, wrap in zip(reciprocal, shift, strict=True)
            )
            target = (first, second, third)
            if target not in positions:
                raise ValueError("Miller support is not closed")
            cycles = (quarter * (sum(point) + sum(target)) / 4) % 1
            action.append((positions[target], exp(-1j * tau * float(cycles))))
        return tuple(action)

    def execute(
        self,
        *,
        point: FractionalPoint,
        miller_indices: tuple[MillerIndex, ...],
        operation_index: int,
        overlap_metric: ComplexMatrix,
        parent_frame: ComplexMatrix,
        trial_coefficients: ComplexMatrix,
        retained_frame: ComplexMatrix,
        residual_tolerance: float,
    ) -> _SymmetryReconstruction:
        """Check metric covariance and closure before comparing the two actions.

        Parameters
        ----------
        point, miller_indices, operation_index
            Exact synthetic geometry as in ``plane_wave_action``.
        overlap_metric, parent_frame
            Positive Hermitian S and S-orthonormal parent columns in Miller order.
        trial_coefficients, retained_frame
            Raw C and orthonormal W in parent coordinates, with equal shapes.
            C need not be orthonormal. No additional S belongs in W†C.
        residual_tolerance
            Finite built-in float in (0,1) for synthetic dimensionless defects.
            Not a rank threshold, uncertainty certificate or material criterion.

        Returns
        -------
        _SymmetryReconstruction
            Actions in the original frames, raw overlap and residuals. These do
            not by themselves establish a representation of the entire group.

        Raises
        ------
        TypeError, ValueError
            For invalid data, unresolved frames or a failed consistency check.
        FloatingPointError, numpy.linalg.LinAlgError
            On nonfinite arithmetic or failure of a numerical factorization.
        """
        if type(residual_tolerance) is not float:
            raise TypeError("residual tolerance must be a built-in float")
        if not 0.0 < residual_tolerance < 1.0:
            raise ValueError("residual tolerance must lie in (0,1)")
        action = self.plane_wave_action(
            point=point, miller_indices=miller_indices, operation_index=operation_index
        )
        matrices = (overlap_metric, parent_frame, trial_coefficients, retained_frame)
        for matrix in matrices:
            if type(matrix) is not np.ndarray or matrix.dtype != np.complex128:
                raise TypeError("expected complex128 arrays")
            if matrix.ndim != 2 or not matrix.size or not np.isfinite(matrix).all():
                raise ValueError("expected nonempty finite matrices")
        size = len(action)
        bands = parent_frame.shape[1]
        if (
            overlap_metric.shape != (size, size)
            or parent_frame.shape[0] != size
            or bands > size
            or trial_coefficients.shape != retained_frame.shape
            or retained_frame.shape[0] != bands
            or retained_frame.shape[1] > bands
        ):
            raise ValueError("incompatible Miller, parent or orbital dimensions")
        if not np.array_equal(overlap_metric, overlap_metric.conj().T):
            raise ValueError("overlap metric must be Hermitian")
        with np.errstate(over="raise", invalid="raise", divide="raise"):
            metric_spectrum = np.linalg.eigvalsh(overlap_metric)
            if not np.isfinite(metric_spectrum).all() or metric_spectrum[0] <= (
                np.sqrt(np.finfo(float).eps) * metric_spectrum[-1]
            ):
                raise ValueError("overlap metric is not resolved positive definite")
            # S = L†L. Scale by λ_min so the defect bounds that in orthonormal
            # coordinates, even when the whole metric is very small.
            factor = np.linalg.cholesky(overlap_metric).conj().T
            rows = [row for row, _ in action]
            phase = np.array([value for _, value in action], dtype=np.complex128)
            rotated_metric = (
                phase.conj()[:, None] * overlap_metric[np.ix_(rows, rows)] * phase
            )
            metric_defect = self._defect(
                residual=(rotated_metric - overlap_metric) / metric_spectrum[0],
                tolerance=residual_tolerance,
                name="metric covariance",
            )
            parent = factor @ parent_frame
            self._defect(
                residual=parent.conj().T @ parent - np.eye(bands),
                tolerance=residual_tolerance,
                name="parent orthonormality",
            )
            self._defect(
                residual=retained_frame.conj().T @ retained_frame
                - np.eye(retained_frame.shape[1]),
                tolerance=residual_tolerance,
                name="retained orthonormality",
            )
            rotated = np.empty_like(parent_frame)
            rotated[rows] = phase[:, None] * parent_frame
            rotated_parent = factor @ rotated
            parent_action, parent_leakage = self._restrict(
                frame=parent,
                transformed=rotated_parent,
                tolerance=residual_tolerance,
                name="parent",
            )
            trial_scales = np.linalg.svdvals(trial_coefficients)
            if not np.isfinite(trial_scales).all() or trial_scales[-1] <= (
                np.sqrt(np.finfo(float).eps) * trial_scales[0]
            ):
                raise ValueError("trial frame is not resolved independent")
            # QR is internal to the trial restriction. C = F R, D_C = R⁻¹ D_F R.
            frame, triangular = np.linalg.qr(trial_coefficients)
            trial_restriction, trial_leakage = self._restrict(
                frame=parent @ frame,
                transformed=rotated_parent @ frame,
                tolerance=residual_tolerance,
                name="trial",
            )
            trial_action = np.linalg.solve(triangular, trial_restriction @ triangular)
            retained_action, retained_leakage = self._restrict(
                frame=parent @ retained_frame,
                transformed=rotated_parent @ retained_frame,
                tolerance=residual_tolerance,
                name="retained",
            )
            overlap = retained_frame.conj().T @ trial_coefficients
            intertwining_defect = self._defect(
                residual=retained_action.conj().T @ overlap @ trial_action - overlap,
                tolerance=residual_tolerance,
                name="raw intertwining",
            )
        return _SymmetryReconstruction(
            parent_action=self._rows(matrix=parent_action),
            trial_action=self._rows(matrix=trial_action),
            retained_action=self._rows(matrix=retained_action),
            raw_overlap=self._rows(matrix=overlap),
            metric_defect=metric_defect,
            parent_leakage=parent_leakage,
            trial_leakage=trial_leakage,
            retained_leakage=retained_leakage,
            intertwining_defect=intertwining_defect,
        )

    def _restrict(
        self,
        *,
        frame: ComplexMatrix,
        transformed: ComplexMatrix,
        tolerance: float,
        name: str,
    ) -> tuple[ComplexMatrix, float]:
        """Check ambient leakage before admitting an orthonormal-frame restriction."""
        restriction = frame.conj().T @ transformed
        leakage = self._defect(
            residual=transformed - frame @ restriction,
            tolerance=tolerance,
            name=f"{name} leakage",
        )
        self._defect(
            residual=restriction.conj().T @ restriction - np.eye(frame.shape[1]),
            tolerance=tolerance,
            name=f"{name} unitarity",
        )
        return restriction, leakage

    def _defect(self, *, residual: ComplexMatrix, tolerance: float, name: str) -> float:
        """Reject nonfinite or excessive dimensionless Frobenius residuals."""
        norm = float(np.linalg.norm(residual))
        if not isfinite(norm):
            raise FloatingPointError(f"nonfinite {name}")
        if norm > tolerance:
            raise ValueError(f"failed {name}")
        return norm

    def _rows(self, *, matrix: ComplexMatrix) -> MatrixRows:
        """Detach finite action or overlap coefficients from array storage."""
        if not np.isfinite(matrix).all():
            raise FloatingPointError("nonfinite reconstruction")
        return tuple(tuple(complex(entry) for entry in row) for row in matrix)
