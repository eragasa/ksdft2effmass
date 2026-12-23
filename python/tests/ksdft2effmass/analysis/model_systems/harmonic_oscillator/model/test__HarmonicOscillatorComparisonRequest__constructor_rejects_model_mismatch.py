"""Software verification of HarmonicOscillatorComparisonRequest.

Evidence profile: routine

Scope: constructor rejects mismatched models.
"""

import pytest

from ksdft2effmass.analysis.model_systems import (
    DirichletBoundaryCondition,
    DirichletInterval,
    UniformCartesianGrid1D,
)
from ksdft2effmass.analysis.model_systems.harmonic_oscillator import (
    HarmonicOscillatorAnalytical,
    HarmonicOscillatorComparisonRequest,
    HarmonicOscillatorFiniteDifference,
    HarmonicOscillatorLadderOperators,
    HarmonicOscillatorNondimensionalizer,
    ScalarQuantity,
    Unitless,
)
from ksdft2effmass.operators import LadderOperator1D

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = HarmonicOscillatorComparisonRequest


class TestHarmonicOscillatorComparisonRequest:
    """Own this HarmonicOscillatorComparisonRequest requirement."""

    @staticmethod
    def analytical(*, omega: float = 1.0) -> HarmonicOscillatorAnalytical:
        """Return valid dimensionless analytical oscillator parameters."""
        return HarmonicOscillatorAnalytical(
            HarmonicOscillatorNondimensionalizer().execute(
                hbar=1.0, mass=1.0, omega=omega
            )
        )

    @staticmethod
    def finite_difference(
        analytical: HarmonicOscillatorAnalytical,
    ) -> HarmonicOscillatorFiniteDifference:
        """Return one oscillator on a symmetric homogeneous Dirichlet interval."""
        return HarmonicOscillatorFiniteDifference(
            analytical,
            DirichletInterval(
                UniformCartesianGrid1D(
                    ScalarQuantity(-1.0, Unitless()),
                    ScalarQuantity(1.0, Unitless()),
                    ScalarQuantity(0.5, Unitless()),
                ),
                DirichletBoundaryCondition(ScalarQuantity(0.0, Unitless())),
            ),
        )

    def test__HarmonicOscillatorComparisonRequest__constructor_rejects_model_mismatch(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-HO-004

        Requirement: one request binds all three exact model types to a shared
        analytical definition and requires the retained dimension not to exceed the
        spatial dimension.

        Acceptance: A wrong model type, a different analytical definition, and an
        oversized retained ladder space raise the documented exception categories.
        """
        analytical = self.analytical()
        finite_difference = self.finite_difference(analytical)
        ladder = HarmonicOscillatorLadderOperators(analytical, LadderOperator1D(1))

        with pytest.raises(TypeError, match="analytical must be"):
            HarmonicOscillatorComparisonRequest(True, finite_difference, ladder)  # type: ignore[arg-type]
        with pytest.raises(ValueError, match="must share"):
            HarmonicOscillatorComparisonRequest(
                analytical,
                self.finite_difference(self.analytical(omega=2.0)),
                ladder,
            )
        with pytest.raises(ValueError, match="exceeds the spatial dimension"):
            HarmonicOscillatorComparisonRequest(
                analytical,
                finite_difference,
                HarmonicOscillatorLadderOperators(analytical, LadderOperator1D(4)),
            )
