"""Software verification of HarmonicOscillatorComparator.

Evidence profile: routine

Scope: execute requires bound request.
"""

import pytest

from ksdft2effmass.analysis.model_systems import (
    DirichletBoundaryCondition,
    DirichletInterval,
    UniformCartesianGrid1D,
)
from ksdft2effmass.analysis.model_systems.harmonic_oscillator import (
    HarmonicOscillatorAnalytical,
    HarmonicOscillatorComparator,
    HarmonicOscillatorComparisonRequest,
    HarmonicOscillatorFiniteDifference,
    HarmonicOscillatorLadderOperators,
    HarmonicOscillatorNondimensionalizer,
    ScalarQuantity,
    Unitless,
)
from ksdft2effmass.operators import LadderOperator1D

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = HarmonicOscillatorComparator


class TestHarmonicOscillatorComparator:
    """Own this HarmonicOscillatorComparator requirement."""

    @staticmethod
    def request(
        *, spacing: float = 0.5, retained_dimension: int = 1
    ) -> HarmonicOscillatorComparisonRequest:
        """Return one dimensionless comparison request."""
        analytical = HarmonicOscillatorAnalytical(
            HarmonicOscillatorNondimensionalizer().execute(
                hbar=1.0, mass=1.0, omega=1.0
            )
        )
        return HarmonicOscillatorComparisonRequest(
            analytical=analytical,
            finite_difference=HarmonicOscillatorFiniteDifference(
                analytical=analytical,
                interval=DirichletInterval(
                    grid=UniformCartesianGrid1D(
                        ScalarQuantity(-1.0, Unitless()),
                        ScalarQuantity(1.0, Unitless()),
                        ScalarQuantity(spacing, Unitless()),
                    ),
                    boundary_condition=DirichletBoundaryCondition(
                        ScalarQuantity(0.0, Unitless())
                    ),
                ),
            ),
            ladder_operators=HarmonicOscillatorLadderOperators(
                analytical=analytical,
                ladder_operator=LadderOperator1D(retained_dimension),
            ),
        )

    def test__HarmonicOscillatorComparator__execute_requires_bound_request(
        self,
    ) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-HO-008

        Requirement: execute accepts its exact three-model request type and rejects
        values outside that public contract.

        Acceptance: A Boolean request raises TypeError, while one admissible request
        produces a result bound to the exact request.
        """
        comparator = HarmonicOscillatorComparator()

        with pytest.raises(TypeError, match="request must be"):
            comparator.execute(True)  # type: ignore[arg-type]
        request = self.request()
        assert comparator.execute(request).request is request
