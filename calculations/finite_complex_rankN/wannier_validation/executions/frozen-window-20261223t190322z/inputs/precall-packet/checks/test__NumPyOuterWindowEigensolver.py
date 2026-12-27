"""Software checks with prescribed values; a real eigensolve is forbidden."""

from struct import pack

import numpy as np
import pytest
from numpy.typing import NDArray
from numpy_outer_window_eigensolver import NumPyOuterWindowEigensolver
from projectkoios.operators.reduction.outer_window.selection import (
    FrozenNeighborProjector,
    FrozenOuterWindowRequest,
    FrozenOuterWindowSelector,
)

type _Array = NDArray[np.generic]


class _PrescribedEigh:
    def __init__(self, values: _Array, vectors: _Array) -> None:
        self.values = values
        self.vectors = vectors
        self.calls: list[tuple[_Array, str]] = []

    def __call__(self, matrix: _Array, *, UPLO: str) -> tuple[_Array, _Array]:
        self.calls.append((matrix, UPLO))
        return self.values, self.vectors


class TestNumPyOuterWindowEigensolver:
    _SCORE = ((1 + 0j, 0.5j), (-0.5j, 0.25 + 0j))

    @pytest.fixture(autouse=True)
    def _forbid_real_eigh(self, monkeypatch: pytest.MonkeyPatch) -> None:
        def forbidden(matrix: _Array, *, UPLO: str) -> tuple[_Array, _Array]:
            raise AssertionError("mock-only tests must not call the real eigensolver")

        monkeypatch.setattr(np.linalg, "eigh", forbidden)

    def test__NumPyOuterWindowEigensolver__diagonalize_preserves_eigenvalue_column_pairs(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        values = np.array((0.25, 0.75), dtype=np.float64)
        vectors = np.array(
            ((0, complex(-0.0, 1.0)), (1, 0)), dtype=np.complex128, order="F"
        )
        stub = _PrescribedEigh(values, vectors)
        monkeypatch.setattr(np.linalg, "eigh", stub)

        result = NumPyOuterWindowEigensolver().diagonalize(self._SCORE)

        assert len(stub.calls) == 1
        matrix, triangle = stub.calls[0]
        assert triangle == "L"
        assert matrix.dtype.str == "<c16" and matrix.flags.c_contiguous
        assert matrix.shape == (2, 2)
        assert matrix.tobytes(order="C") == b"".join(
            pack("<dd", z.real, z.imag) for row in self._SCORE for z in row
        )
        values[0], vectors[0, 1] = -9.0, 99j
        assert result.eigenvalues == (0.25, 0.75)
        assert result.vectors == ((0j, 1j), (1 + 0j, 0j))
        assert pack("<d", result.vectors[0][1].real) == pack("<d", -0.0)

    @pytest.mark.parametrize("layout", ["complex64", "big-endian", "wrong-shape"])
    def test__NumPyOuterWindowEigensolver__diagonalize_rejects_malformed_eigenvectors(
        self, monkeypatch: pytest.MonkeyPatch, layout: str
    ) -> None:
        bad: dict[str, _Array] = {
            "complex64": np.ones((2, 2), dtype=np.complex64),
            "big-endian": np.ones((2, 2), dtype=">c16"),
            "wrong-shape": np.ones((2, 1), dtype=np.complex128),
        }
        stub = _PrescribedEigh(np.array((0.25, 0.75), dtype=np.float64), bad[layout])
        monkeypatch.setattr(np.linalg, "eigh", stub)
        with pytest.raises(
            ValueError, match="unexpected Hermitian eigenvector dtype or extent"
        ):
            NumPyOuterWindowEigensolver().diagonalize(self._SCORE)
        assert len(stub.calls) == 1

    @pytest.mark.parametrize("layout", ["float32", "big-endian", "wrong-count"])
    def test__NumPyOuterWindowEigensolver__diagonalize_rejects_malformed_eigenvalues(
        self, monkeypatch: pytest.MonkeyPatch, layout: str
    ) -> None:
        bad: dict[str, _Array] = {
            "float32": np.ones(2, dtype=np.float32),
            "big-endian": np.ones(2, dtype=">f8"),
            "wrong-count": np.ones(1, dtype=np.float64),
        }
        stub = _PrescribedEigh(bad[layout], np.eye(2, dtype=np.complex128))
        monkeypatch.setattr(np.linalg, "eigh", stub)
        with pytest.raises(
            ValueError, match="unexpected Hermitian eigenvalue dtype or extent"
        ):
            NumPyOuterWindowEigensolver().diagonalize(self._SCORE)
        assert len(stub.calls) == 1

    def test__NumPyOuterWindowEigensolver__diagonalize_propagates_backend_failure(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        calls: list[_Array] = []

        def fail(matrix: _Array, *, UPLO: str) -> tuple[_Array, _Array]:
            calls.append(matrix)
            raise np.linalg.LinAlgError("prescribed failure")

        monkeypatch.setattr(np.linalg, "eigh", fail)
        with pytest.raises(np.linalg.LinAlgError, match="prescribed failure"):
            NumPyOuterWindowEigensolver().diagonalize(self._SCORE)
        assert len(calls) == 1

    def test__NumPyOuterWindowEigensolver__compatibility_leaves_selection_to_owner(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        # Separate two-direction software control, not the KSD Stage 2 cases.
        stub = _PrescribedEigh(
            np.array((0.0, 1.0), dtype=np.float64),
            np.array(((0, 1), (1, 0)), dtype=np.complex128),
        )
        monkeypatch.setattr(np.linalg, "eigh", stub)
        neighbor = FrozenNeighborProjector(((1, 0, 0), (0, 0, 0), (0, 0, 0)), 1.0)
        request = FrozenOuterWindowRequest(((1, 0), (0, 1), (0, 0)), (neighbor,), 1)

        result = FrozenOuterWindowSelector(NumPyOuterWindowEigensolver()).execute(
            request
        )

        assert len(stub.calls) == 1
        assert stub.calls[0][0].tolist() == [[1, 0], [0, 0]]
        assert result.coefficient_frame == ((1 + 0j,), (0j,))
        assert result.eigenvalues_descending == (1.0, 0.0)
        assert result.cutoff_gap == 1.0
