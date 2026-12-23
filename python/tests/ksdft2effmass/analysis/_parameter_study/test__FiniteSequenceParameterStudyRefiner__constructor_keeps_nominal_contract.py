"""Software verification of FiniteSequenceParameterStudyRefiner.

Evidence profile: routine

Scope: constructor keeps nominal contract.
"""

from dataclasses import FrozenInstanceError

import pytest

from ksdft2effmass.analysis._parameter_study import (
    FiniteSequenceParameterStudyRefiner,
    ParameterStudyRefinementIdentity,
    ParameterStudyRefiner,
)

from .resources.finite_sequence_cases import (
    make_refiner,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = FiniteSequenceParameterStudyRefiner


class TestFiniteSequenceParameterStudyRefiner:
    """Own this FiniteSequenceParameterStudyRefiner requirement."""

    def test__FiniteSequenceParameterStudyRefiner__constructor_keeps_nominal_contract(
        self,
    ) -> None:
        """Evidence ID: SV-PLANE-WAVE-STUDY-002

        Requirement: Adaptive algorithms use the nominal ``ParameterStudyRefiner``
        ABC and explicit concrete subclasses rather than structural discovery.

        Acceptance: The system under test is a nominal immutable subclass with exact
        algorithm and configuration identities.
        """
        refiner = make_refiner()
        assert issubclass(SUT, ParameterStudyRefiner)
        assert isinstance(refiner, ParameterStudyRefiner)
        assert refiner.refinement_identity.value == "finite-sequence.v1"
        assert refiner.configuration_identity.value == "finite-sequence.cutoff.v1"
        with pytest.raises(FrozenInstanceError):
            refiner._refinement_identity = ParameterStudyRefinementIdentity(  # type: ignore[misc]
                "replacement"
            )
