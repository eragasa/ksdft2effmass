"""Adapter software controls. A real NumPy SVD is forbidden in this suite."""

from pathlib import Path
from struct import pack

import numpy as np
import pytest
from numpy.typing import NDArray
from numpy_projected_trial_svd import NumPyProjectedTrialSVD
from projectkoios.operators.reduction.projected_trial.initialization import (
    ProjectedTrialInitializationRequest,
    ProjectedTrialInitializationSuccess,
    ProjectedTrialInitializer,
    ProjectedTrialMatrix,
)

type _Array = NDArray[np.generic]
type _Rows = tuple[tuple[complex, ...], ...]


class _PrescribedSVD:
    def __init__(self, left: _Array, values: _Array, right_h: _Array) -> None:
        self.factors = left, values, right_h
        self.inputs: list[tuple[_Array, bool, bool, bool]] = []

    def __call__(
        self, matrix: _Array, *, full_matrices: bool, compute_uv: bool, hermitian: bool
    ) -> tuple[_Array, _Array, _Array]:
        self.inputs.append((matrix, full_matrices, compute_uv, hermitian))
        return self.factors


def _matrix(rows: _Rows) -> ProjectedTrialMatrix:
    return ProjectedTrialMatrix(
        len(rows),
        len(rows[0]),
        b"".join(pack("<dd", z.real, z.imag) for row in rows for z in row),
    )


class TestNumPyProjectedTrialSVD:
    _OVERLAP = ((0j, 0j), (2 + 0j, 0j), (0j, 0.5j))

    @pytest.fixture(autouse=True)
    def _forbid_real_svd(self, monkeypatch: pytest.MonkeyPatch) -> None:
        def forbidden(
            matrix: _Array, *, full_matrices: bool, compute_uv: bool, hermitian: bool
        ) -> tuple[_Array, _Array, _Array]:
            raise AssertionError("the mock-only suite must not call NumPy SVD")

        monkeypatch.setattr(np.linalg, "svd", forbidden)

    def test__NumPyProjectedTrialSVD__factorize_preserves_factor_order_and_bytes(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        sign_bit = complex(-0.0, -0.0)
        left = np.array(((sign_bit, 0), (0, 1), (1, 0)), dtype=np.complex128)
        right_h = np.array(((0, 1j), (1, 0)), dtype=np.complex128)
        values = np.array((0.5, 2.0), dtype=np.float64)
        expected_left = left.tobytes(order="C")
        expected_right = right_h.tobytes(order="C")
        assert expected_left.startswith(pack("<dd", -0.0, -0.0))
        stub = _PrescribedSVD(left, values, right_h)
        monkeypatch.setattr(np.linalg, "svd", stub)

        factors = NumPyProjectedTrialSVD().factorize(self._OVERLAP)

        assert len(stub.inputs) == 1
        matrix, full_matrices, compute_uv, hermitian = stub.inputs[0]
        assert (full_matrices, compute_uv, hermitian) == (False, True, False)
        assert matrix.dtype.str == "<c16" and matrix.shape == (3, 2)
        assert matrix.strides == (32, 16) and matrix.flags.c_contiguous
        assert matrix.tobytes(order="C") == _matrix(self._OVERLAP).payload
        left[0, 0], right_h[0, 0], values[0] = 99j, -99j, 0.0
        assert factors.left.payload == expected_left
        assert factors.right_adjoint.payload == expected_right
        assert factors.singular_values == (0.5, 2.0)

    @pytest.mark.parametrize(
        "layout",
        ["complex64", "big-endian", "fortran-order", "strided", "wrong-shape"],
    )
    def test__NumPyProjectedTrialSVD__factorize_rejects_unsupported_factor_layout(
        self, monkeypatch: pytest.MonkeyPatch, layout: str
    ) -> None:
        bad_factors: dict[str, _Array] = {
            "complex64": np.ones((3, 2), dtype=np.complex64),
            "big-endian": np.ones((3, 2), dtype=">c16"),
            "fortran-order": np.ones((3, 2), dtype=np.complex128, order="F"),
            "strided": np.ones((3, 4), dtype=np.complex128)[:, ::2],
            "wrong-shape": np.ones((2, 2), dtype=np.complex128),
        }
        stub = _PrescribedSVD(
            bad_factors[layout],
            np.array((0.5, 2.0), dtype=np.float64),
            np.eye(2, dtype=np.complex128),
        )
        monkeypatch.setattr(np.linalg, "svd", stub)
        with pytest.raises(ValueError, match="unsupported complex SVD factor layout"):
            NumPyProjectedTrialSVD().factorize(self._OVERLAP)
        assert len(stub.inputs) == 1

    @pytest.mark.parametrize(
        "layout", ["float32", "big-endian", "strided", "wrong-count"]
    )
    def test__NumPyProjectedTrialSVD__factorize_rejects_unsupported_diagnostic_layout(
        self, monkeypatch: pytest.MonkeyPatch, layout: str
    ) -> None:
        bad_values: dict[str, _Array] = {
            "float32": np.ones(2, dtype=np.float32),
            "big-endian": np.ones(2, dtype=">f8"),
            "strided": np.ones(4, dtype=np.float64)[::2],
            "wrong-count": np.ones(3, dtype=np.float64),
        }
        stub = _PrescribedSVD(
            np.ones((3, 2), dtype=np.complex128),
            bad_values[layout],
            np.eye(2, dtype=np.complex128),
        )
        monkeypatch.setattr(np.linalg, "svd", stub)
        with pytest.raises(ValueError, match="unsupported singular-value layout"):
            NumPyProjectedTrialSVD().factorize(self._OVERLAP)
        assert len(stub.inputs) == 1

    def test__NumPyProjectedTrialSVD__factorize_propagates_failure_without_retry(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        calls: list[_Array] = []

        def fail(
            matrix: _Array, *, full_matrices: bool, compute_uv: bool, hermitian: bool
        ) -> tuple[_Array, _Array, _Array]:
            calls.append(matrix)
            raise np.linalg.LinAlgError("prescribed failure")

        monkeypatch.setattr(np.linalg, "svd", fail)
        with pytest.raises(np.linalg.LinAlgError, match="prescribed failure"):
            NumPyProjectedTrialSVD().factorize(self._OVERLAP)
        assert len(calls) == 1

    def test__NumPyProjectedTrialSVD__compatibility_keeps_owner_return_payload_untouched(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        # A separate software control, not either of the sealed Stage 1 cases.
        outer = _matrix(((1, 0, 0), (0, 1j, 0), (0, 0, 0), (0, 0, 1)))
        trials = _matrix(((2j, 0, 0), (0, 1j, 0), (1, 1j, -1), (0, 0, -3j)))
        left = np.diag(np.array((1j, 1, -1j), dtype=np.complex128))
        stub = _PrescribedSVD(
            left,
            np.array((2.0, 1.0, 3.0), dtype=np.float64),
            np.eye(3, dtype=np.complex128),
        )
        monkeypatch.setattr(np.linalg, "svd", stub)
        request = ProjectedTrialInitializationRequest(outer, trials, 0.5)

        result = ProjectedTrialInitializer(NumPyProjectedTrialSVD()).execute(request)

        assert isinstance(result, ProjectedTrialInitializationSuccess)
        assert len(stub.inputs) == 1
        assert result.minimum_projected_singular_value == 1.0
        payload = result.frame.payload
        assert type(payload) is bytes and len(payload) == 192
        # The lift sums with a zero seed. Spell the expected positive real
        # zero explicitly; Python's -1j literal has a negative real zero.
        expected = _matrix(((1j, 0, 0), (0, 1j, 0), (0, 0, 0), (0, 0, complex(0, -1))))
        assert payload == expected.payload
        # The capture should write exactly the record's existing bytes.
        path = tmp_path / "returned.bin"
        assert path.write_bytes(payload) == 192
        assert path.read_bytes() == payload
        assert result.frame.payload is payload
