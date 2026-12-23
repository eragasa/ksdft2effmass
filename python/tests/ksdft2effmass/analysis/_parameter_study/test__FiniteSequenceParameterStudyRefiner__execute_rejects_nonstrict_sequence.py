"""Software verification of FiniteSequenceParameterStudyRefiner.

Evidence profile: routine

Scope: execute rejects nonstrict sequence.
"""

import pytest

from ksdft2effmass.analysis._parameter_study import (
    FiniteSequenceParameterStudyRefiner,
    ParameterStudyRefinementFailure,
    ParameterStudyRefinementFailureCode,
    ParameterStudyRefinementOutcome,
)

from .resources.finite_sequence_cases import (
    make_refiner,
    make_request,
    make_revision,
    make_state,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = FiniteSequenceParameterStudyRefiner


class TestFiniteSequenceParameterStudyRefiner:
    """Own this FiniteSequenceParameterStudyRefiner requirement."""

    def test__FiniteSequenceParameterStudyRefiner__execute_rejects_nonstrict_sequence(
        self,
    ) -> None:
        """Evidence ID: SV-PLANE-WAVE-STUDY-006

        Requirement: The finite candidate sequence is strictly increasing.

        Acceptance: Equal adjacent values return the exact closed invalid result.
        """
        revision = make_revision((30.0, 30.0))
        result = make_refiner().execute(make_request(revision, make_state(), 2))
        assert type(result) is ParameterStudyRefinementFailure
        assert result.outcome is ParameterStudyRefinementOutcome.INVALID
        assert result.code is (
            ParameterStudyRefinementFailureCode.CANDIDATE_SEQUENCE_NOT_INCREASING
        )
