"""Software verification of BoundaryPhaseStudyResult.

Evidence profile: routine

Scope: constructor keeps absent state metrics.
"""

import pytest

from ksdft2effmass.analysis.finite_domains import (
    BoundaryPhaseStudyResult,
    FiniteDomainScalarMetric,
)
from ksdft2effmass.operators import PhysicalUnit
from ksdft2effmass.solid_state import (
    BoundaryTwistMesh,
    FiniteLatticeShape,
    LatticeDimension,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = BoundaryPhaseStudyResult


class TestBoundaryPhaseStudyResult:
    """Own this BoundaryPhaseStudyResult requirement."""

    def test__BoundaryPhaseStudyResult__constructor_keeps_absent_state_metrics(
        self,
    ) -> None:
        """Evidence ID: SV-ANALYSIS-BOUNDARY-PHASE-001

        Requirement: Unavailable state-only values correspond to zero below-edge states
        and are omitted, not zero-filled, in center and width summaries.

        Acceptance: One missing synthetic value yields one no-bound-state case and
        summaries over the two available values; contradictory absence raises.
        """
        mesh = BoundaryTwistMesh(LatticeDimension.TWO, (1, 3))
        result = BoundaryPhaseStudyResult(
            identifier="boundary_phase",
            metric=FiniteDomainScalarMetric(
                "synthetic_binding_energy", PhysicalUnit("electron_volt")
            ),
            shape=FiniteLatticeShape(LatticeDimension.TWO, (4, 4)),
            mesh=mesh,
            metric_values=(-0.2, None, -0.1),
            below_edge_state_counts=(1, 0, 1),
        )

        assert result.no_bound_state_count == 1
        assert result.band_center == pytest.approx(-0.15)
        assert result.band_width == pytest.approx(0.1)
        with pytest.raises(ValueError, match="zero below-edge"):
            BoundaryPhaseStudyResult(
                identifier="bad",
                metric=FiniteDomainScalarMetric(
                    "synthetic_binding_energy", PhysicalUnit("electron_volt")
                ),
                shape=result.shape,
                mesh=mesh,
                metric_values=(-0.2, None, -0.1),
                below_edge_state_counts=(1, 1, 1),
            )
