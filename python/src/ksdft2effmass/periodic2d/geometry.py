"""PhysKit-backed direct and reciprocal geometry for periodic two dimensions."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Self

import numpy as np
from numpy.typing import NDArray
from projectkoios.physkit.periodic.lattice import (
    DirectLattice2D,
    DirectLatticeMetric,
    ReciprocalLattice2D,
)
from projectkoios.physkit.periodic.lattice.finite_domain import (
    LatticeDimension,
    LatticeDisplacement,
)
from projectkoios.physkit.units import (
    ModelSystemUnitConverter,
    PhysicalUnit,
    VectorQuantity,
)


@dataclass(frozen=True, slots=True)
class Periodic2DLatticeGeometry:
    """Retain an immutable snapshot of a two-dimensional direct lattice.

    Primitive direct-lattice vectors are columns of the matrix represented by
    ``primitive_basis_rows`` and use the explicit physical length unit selected by the
    caller. Fresh PhysKit lattice objects are reconstructed from the immutable scalar
    snapshot so returned arrays cannot mutate this value.
    """

    primitive_basis_rows: tuple[tuple[float, float], tuple[float, float]]
    lattice_unit: PhysicalUnit

    def __post_init__(self) -> None:
        """Check the snapshot and let PhysKit validate the primitive vectors."""
        self._validate_primitive_basis()
        if type(self.lattice_unit) is not PhysicalUnit:
            raise TypeError("lattice_unit must be PhysicalUnit")
        if not ModelSystemUnitConverter.compatible(
            left=self.lattice_unit, right=PhysicalUnit(expression="meter")
        ):
            raise ValueError("lattice_unit must have length dimensionality")
        _ = self.direct_lattice

    def _validate_primitive_basis(self) -> None:
        """Require an immutable two-by-two snapshot of finite built-in floats."""
        rows: tuple[tuple[float, float], tuple[float, float]] = (
            self.primitive_basis_rows
        )
        if type(rows) is not tuple or len(rows) != 2:
            raise TypeError("primitive_basis_rows must be a two-row tuple")
        if any(type(row) is not tuple or len(row) != 2 for row in rows):
            raise TypeError("primitive_basis_rows must contain two-component tuples")
        if any(type(component) is not float for row in rows for component in row):
            raise TypeError("primitive_basis_rows must contain built-in floats")
        if any(not math.isfinite(component) for row in rows for component in row):
            raise ValueError("primitive_basis_rows must be finite")

    @classmethod
    def from_direct_lattice(
        cls,
        direct_lattice: DirectLattice2D,
        lattice_unit: PhysicalUnit,
    ) -> Self:
        """Snapshot one exact PhysKit two-dimensional direct lattice."""
        if type(direct_lattice) is not DirectLattice2D:
            raise TypeError("direct_lattice must be the exact PhysKit DirectLattice2D")
        basis = direct_lattice.A
        return cls(
            primitive_basis_rows=(
                (float(basis[0, 0]), float(basis[0, 1])),
                (float(basis[1, 0]), float(basis[1, 1])),
            ),
            lattice_unit=lattice_unit,
        )

    @property
    def direct_lattice(self) -> DirectLattice2D:
        """Return a fresh PhysKit direct lattice with column primitive vectors."""
        basis = np.asarray(self.primitive_basis_rows, dtype=np.float64)
        return DirectLattice2D(a1=basis[:, 0], a2=basis[:, 1])

    @property
    def direct_metric(self) -> DirectLatticeMetric:
        """Return the PhysKit metric derived from the exact direct lattice."""
        return DirectLatticeMetric(self.direct_lattice)

    @property
    def reciprocal_lattice(self) -> ReciprocalLattice2D:
        """Return the PhysKit reciprocal lattice satisfying ``A.T @ B = 2 pi I``."""
        return ReciprocalLattice2D.from_direct_lattice(self.direct_lattice)

    @property
    def reciprocal_lattice_unit(self) -> PhysicalUnit:
        """Return the physical inverse-length unit dual to ``lattice_unit``."""
        return PhysicalUnit(f"1 / ({self.lattice_unit.expression})")

    def direct_translation(self, displacement: LatticeDisplacement) -> VectorQuantity:
        """Return ``R_n = A n`` with the declared physical length unit."""
        if type(displacement) is not LatticeDisplacement:
            raise TypeError("displacement must be an exact LatticeDisplacement")
        if displacement.dimension is not LatticeDimension.TWO:
            raise ValueError("displacement must have lattice dimension two")
        indices = np.asarray(displacement.components, dtype=np.int64)
        return VectorQuantity(self.direct_lattice.vector(indices), self.lattice_unit)

    def bloch_wavevector(
        self,
        reduced_coordinates: tuple[float, float],
    ) -> VectorQuantity:
        """Compute the Cartesian wavevector ``k = B q`` using reciprocal basis ``B``.

        Parameters
        ----------
        reduced_coordinates : tuple[float, float]
            Two finite dimensionless built-in floats in primitive-vector order,
            not folded into a cell.

        Returns
        -------
        VectorQuantity
            Two finite binary64 components in the inverse of the lattice length unit.

        Raises
        ------
        TypeError
            If the input is not a two-component tuple of built-in floats.
        ValueError
            If an input component is nonfinite or the product contains a
            nonfinite component, which PhysKit rejects at quantity construction.
        FloatingPointError
            If NumPy raises on overflow or invalid arithmetic before the
            product reaches the quantity constructor.
        """
        if type(reduced_coordinates) is not tuple or len(reduced_coordinates) != 2:
            raise TypeError("reduced_coordinates must be a two-component tuple")
        if any(type(component) is not float for component in reduced_coordinates):
            raise TypeError("reduced_coordinates must contain built-in floats")
        if any(not math.isfinite(component) for component in reduced_coordinates):
            raise ValueError("reduced_coordinates must be finite")
        coordinates: NDArray[np.float64] = np.asarray(
            a=reduced_coordinates, dtype=np.float64
        )
        return VectorQuantity(
            magnitude=self.direct_metric.reciprocal_basis @ coordinates,
            unit=self.reciprocal_lattice_unit,
        )

    def reduced_coordinates(
        self,
        bloch_wavevector: VectorQuantity,
    ) -> tuple[float, float]:
        """Solve ``B q = k`` for the physical reciprocal basis ``B``.

        Parameters
        ----------
        bloch_wavevector : VectorQuantity
            Two Cartesian binary64 components in a physical inverse-length unit.

        Returns
        -------
        tuple[float, float]
            Finite dimensionless coordinates in primitive-vector order, without
            folding into a cell.

        Raises
        ------
        TypeError
            If the input is not a vector quantity with a physical unit.
        ValueError
            If the unit is not inverse length or the vector has the wrong shape.
        FloatingPointError
            If any solved coordinate is nonfinite, including binary64 overflow.
        """
        vector: NDArray[np.float64] = self._converted_wavevector(value=bloch_wavevector)
        coordinates: NDArray[np.float64] = np.linalg.solve(
            a=self.direct_metric.reciprocal_basis, b=vector
        )
        # The solve can overflow without signaling a singular matrix.
        if not np.isfinite(coordinates).all():
            raise FloatingPointError("reduced coordinates must remain finite")
        return (float(coordinates[0]), float(coordinates[1]))

    def _converted_wavevector(self, *, value: VectorQuantity) -> NDArray[np.float64]:
        """Return two Cartesian components in this geometry's inverse length unit.

        Parameters
        ----------
        value : VectorQuantity
            Physical wavevector before unit conversion.

        Returns
        -------
        NDArray[np.float64]
            Shape ``(2,)`` input to the reciprocal-basis solve.
        """
        if type(value) is not VectorQuantity:
            raise TypeError("bloch_wavevector must be VectorQuantity")
        if type(value.unit) is not PhysicalUnit:
            raise TypeError("bloch_wavevector must use PhysicalUnit")
        target: PhysicalUnit = self.reciprocal_lattice_unit
        if not ModelSystemUnitConverter.compatible(left=value.unit, right=target):
            raise ValueError("bloch_wavevector must have inverse-length dimensions")
        converted: VectorQuantity = ModelSystemUnitConverter.convert_vector(
            quantity=value, target=target
        )
        if converted.magnitude.shape != (2,):
            raise ValueError("bloch_wavevector dimension must match the direct lattice")
        return converted.magnitude


__all__ = ["Periodic2DLatticeGeometry"]
