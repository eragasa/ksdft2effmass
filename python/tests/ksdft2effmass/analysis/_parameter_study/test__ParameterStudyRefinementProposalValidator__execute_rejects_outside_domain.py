"""Software verification of ParameterStudyRefinementProposalValidator.

Evidence profile: routine

Scope: execute rejects outside domain.
"""

import pytest

from ksdft2effmass.analysis._parameter_study import (
    ParameterFactorKind,
    ParameterStudyCandidate,
    ParameterStudyCandidateIdentity,
    ParameterStudyProposalValidationCode,
    ParameterStudyRefinementOutcome,
    ParameterStudyRefinementProposalInvalid,
    ParameterStudyRefinementProposalValidator,
    ParameterStudyRefinementProposed,
    ParameterStudyRefinementState,
    ParameterStudyRefinementStateIdentity,
)

from .resources.proposal_validation_cases import (
    make_initial_state,
    make_request,
    make_revision,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = ParameterStudyRefinementProposalValidator


class TestParameterStudyRefinementProposalValidator:
    """Own this ParameterStudyRefinementProposalValidator requirement."""

    def test__ParameterStudyRefinementProposalValidator__execute_rejects_outside_domain(
        self,
    ) -> None:
        """Evidence ID: SV-PLANE-WAVE-STUDY-005

        Requirement: A proposal candidate belongs to the exact declared domain.

        Acceptance: An externally constructed out-of-domain candidate returns the
        exact closed domain rejection.
        """
        revision = make_revision()
        request = make_request(revision, make_initial_state())
        outside = ParameterStudyCandidate(
            ParameterStudyCandidateIdentity("candidate.outside"),
            revision.candidates[0].subject_identity,
            ParameterFactorKind.NUMERICAL,
            "wavefunction_cutoff",
            48.0,
            "rydberg",
        )
        proposal = ParameterStudyRefinementProposed(
            ParameterStudyRefinementOutcome.PROPOSED,
            request.refinement_identity,
            request.configuration_identity,
            revision.identity,
            outside,
            ParameterStudyRefinementState(
                ParameterStudyRefinementStateIdentity("state.outside"),
                request.state.identity,
                (outside.identity,),
            ),
        )
        rejected = SUT().execute(request, proposal)
        assert type(rejected) is ParameterStudyRefinementProposalInvalid
        assert rejected.code is (
            ParameterStudyProposalValidationCode.CANDIDATE_OUTSIDE_DOMAIN
        )
