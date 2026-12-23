"""Software verification of ParameterStudyRefinementProposalValidator.

Evidence profile: routine

Scope: execute rejects bad lineage.
"""

from dataclasses import replace

import pytest

from ksdft2effmass.analysis._parameter_study import (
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

    def test__ParameterStudyRefinementProposalValidator__execute_rejects_bad_lineage(
        self,
    ) -> None:
        """Evidence ID: SV-PLANE-WAVE-STUDY-004

        Requirement: Validation establishes predecessor evaluation-prefix closure
        and requires a distinct successor-state identity.

        Acceptance: A predecessor claiming an unevaluated candidate and a proposal
        reusing the predecessor identity return exact rejection codes.
        """
        revision = make_revision()
        malformed_state = ParameterStudyRefinementState(
            ParameterStudyRefinementStateIdentity("state.malformed"),
            None,
            (revision.candidates[1].identity,),
        )
        request = make_request(revision, malformed_state)
        proposal = ParameterStudyRefinementProposed(
            ParameterStudyRefinementOutcome.PROPOSED,
            request.refinement_identity,
            request.configuration_identity,
            revision.identity,
            revision.candidates[0],
            ParameterStudyRefinementState(
                ParameterStudyRefinementStateIdentity("state.successor"),
                malformed_state.identity,
                malformed_state.considered_candidate_identities
                + (revision.candidates[0].identity,),
            ),
        )
        rejected = SUT().execute(request, proposal)
        assert type(rejected) is ParameterStudyRefinementProposalInvalid
        assert rejected.code is (
            ParameterStudyProposalValidationCode.PREDECESSOR_STATE_NOT_EVALUATED_PREFIX
        )

        initial = make_initial_state()
        valid_request = make_request(revision, initial)
        reused_proposal = replace(
            proposal,
            state=ParameterStudyRefinementState(
                initial.identity,
                None,
                (revision.candidates[0].identity,),
            ),
        )
        identity_rejected = SUT().execute(valid_request, reused_proposal)
        assert type(identity_rejected) is ParameterStudyRefinementProposalInvalid
        assert identity_rejected.code is (
            ParameterStudyProposalValidationCode.SUCCESSOR_STATE_IDENTITY_REUSED
        )
