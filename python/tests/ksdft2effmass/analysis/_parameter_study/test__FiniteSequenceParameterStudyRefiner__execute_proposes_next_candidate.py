"""Software verification of FiniteSequenceParameterStudyRefiner.

Evidence profile: routine

Scope: execute proposes next candidate.
"""

import pytest

from ksdft2effmass.analysis._parameter_study import (
    FiniteSequenceParameterStudyRefiner,
    ParameterStudyRefinementFailure,
    ParameterStudyRefinementFailureCode,
    ParameterStudyRefinementOutcome,
    ParameterStudyRefinementProposed,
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

    def test__FiniteSequenceParameterStudyRefiner__execute_proposes_next_candidate(
        self,
    ) -> None:
        """Evidence ID: SV-PLANE-WAVE-STUDY-003

        Requirement: The refiner proposes only the next candidate in the declared
        ordered domain and externalizes exact successor-state lineage.

        Acceptance: The initial request proposes the first candidate; submitting the
        pending state returns insufficient information rather than another proposal.
        """
        revision = make_revision()
        request = make_request(revision, make_state(), 3)
        result = make_refiner().execute(request)
        assert type(result) is ParameterStudyRefinementProposed
        assert result.candidate is revision.candidates[0]
        assert result.state.predecessor_identity == request.state.identity
        assert result.state.considered_candidate_identities == (
            revision.candidates[0].identity,
        )

        pending = make_refiner().execute(make_request(revision, result.state, 2))
        assert type(pending) is ParameterStudyRefinementFailure
        assert (
            pending.outcome is ParameterStudyRefinementOutcome.INSUFFICIENT_INFORMATION
        )
        assert (
            pending.code
            is ParameterStudyRefinementFailureCode.PROPOSED_CANDIDATE_NOT_EVALUATED
        )
