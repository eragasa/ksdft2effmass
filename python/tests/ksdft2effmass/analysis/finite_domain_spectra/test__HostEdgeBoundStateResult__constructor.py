r"""Software verification of ``HostEdgeBoundStateResult``.

Evidence profile: routine

Bounded artifact scope: immutable below-edge indices, binding energies, and selected
window completeness.

Facet and represented meaning

The result prevents any partial window from claiming a complete below-edge count
or no-bound-state outcome.

Intrinsic and cross-object scope

Two synthetic partial windows are tested with contradictory complete statuses.

VVUQ and scientific exclusions

The spectrum is synthetic test data. This is not eigensolver or material validation,
UQ, campaign execution, or human acceptance.
"""

from dataclasses import replace

import numpy as np
import pytest
from scipy import sparse  # type: ignore[import-untyped]

from ksdft2effmass.analysis.finite_domain_spectra import (
    BoundStateSelectionStatus,
    HostEdgeBoundStateResult,
    HostEdgeReference,
)
from ksdft2effmass.operators import (
    ComplexHermitianEigenpairResidualAnalyzer,
    ComplexHermitianEigenpairResult,
    ComplexMatrixQuantity,
    ComplexSparseHermiticityAnalyzer,
    ComplexSparseMatrixQuantity,
    HermitianEigenpairSelection,
    ScalarQuantity,
    Unitless,
    VectorQuantity,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = HostEdgeBoundStateResult


class TestHostEdgeBoundStateResult:
    """Own software evidence for bound-state result completeness."""

    @pytest.mark.parametrize(
        ("indices", "selected_indices", "binding_energies"),
        [
            pytest.param((0, 1), (0, 1), (2.0, 1.0), id="all_below"),
            pytest.param((2,), (), (), id="all_above"),
        ],
    )
    def test_constructor__selection_status__must_match_spectral_coverage(
        self,
        indices: tuple[int, ...],
        selected_indices: tuple[int, ...],
        binding_energies: tuple[float, ...],
    ) -> None:
        """Evidence ID: SV-ANALYSIS-BOUND-STATE-002

        Requirement: Every proper subset is incomplete, including a window
        with only eigenvalues above the cutoff.

        Acceptance: The expected incomplete result can be constructed; an
        otherwise identical complete status raises ``ValueError``.
        """
        spectrum = np.array([-2.0, -1.0, 1.0])
        operator = ComplexSparseMatrixQuantity.from_csr(
            sparse.diags(spectrum, format="csr"), Unitless()
        )
        eigenpairs = ComplexHermitianEigenpairResult(
            operator,
            ComplexSparseHermiticityAnalyzer().execute(
                operator, absolute_tolerance=0.0
            ),
            VectorQuantity(spectrum[list(indices)], Unitless()),
            ComplexMatrixQuantity(
                np.eye(3, dtype=np.complex128)[:, list(indices)], Unitless()
            ),
            HermitianEigenpairSelection.LOWEST,
        )
        residuals = ComplexHermitianEigenpairResidualAnalyzer().execute(
            eigenpairs, absolute_tolerance=0.0
        )
        result = SUT(
            residuals,
            HostEdgeReference("edge", ScalarQuantity(0.0, Unitless())),
            ScalarQuantity(0.0, Unitless()),
            selected_indices,
            VectorQuantity(np.array(binding_energies, dtype=np.float64), Unitless()),
            BoundStateSelectionStatus.INCOMPLETE_SELECTED_WINDOW,
        )

        assert not result.count_is_complete
        assert not result.no_bound_state
        with pytest.raises(ValueError, match="spectral coverage"):
            replace(
                result,
                selection_status=BoundStateSelectionStatus.COMPLETE_BELOW_EDGE,
            )
