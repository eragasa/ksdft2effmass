"""Synthetic test inputs; construction does not evaluate the algorithm."""

from ksdft2effmass.analysis._parameter_study import (
    ParameterFactorKind,
    ParameterStudyCandidate,
    ParameterStudyCandidateIdentity,
    ParameterStudyIdentity,
    ParameterStudyKind,
    ParameterStudyRefinementConfigurationIdentity,
    ParameterStudyRefinementIdentity,
    ParameterStudyRefinementRequest,
    ParameterStudyRefinementState,
    ParameterStudyRefinementStateIdentity,
    ParameterStudyRevision,
    ParameterStudyRevisionIdentity,
    ParameterStudySubjectIdentity,
    QuantityOfInterestDefinition,
    ScalarQuantityOfInterestCriterion,
)
from ksdft2effmass.analysis.qoi import (
    NormalizedObservationRequirementIdentity,
    QuantityOfInterestCompleteness,
    QuantityOfInterestIdentity,
)


def make_revision() -> ParameterStudyRevision:
    """Return one valid finite numerical-convergence domain."""
    subject = ParameterStudySubjectIdentity("model.scalar.non-soc")
    candidates = tuple(
        ParameterStudyCandidate(
            ParameterStudyCandidateIdentity(f"candidate.{index}.{value:g}"),
            subject,
            ParameterFactorKind.NUMERICAL,
            "wavefunction_cutoff",
            value,
            "rydberg",
        )
        for index, value in enumerate((30.0, 36.0, 42.0))
    )
    return ParameterStudyRevision(
        ParameterStudyRevisionIdentity("cutoff-study.revision.1"),
        ParameterStudyIdentity("cutoff-study"),
        ParameterStudyKind.NUMERICAL_CONVERGENCE,
        candidates,
        (
            ScalarQuantityOfInterestCriterion(
                QuantityOfInterestIdentity("total-energy-per-atom"),
                "rydberg_per_atom",
                0.25,
            ),
        ),
        None,
    )


def make_definition() -> QuantityOfInterestDefinition:
    """Return the exact synthetic QoI definition."""
    return QuantityOfInterestDefinition(
        QuantityOfInterestIdentity("total-energy-per-atom"),
        (NormalizedObservationRequirementIdentity("normalized.total-energy"),),
        QuantityOfInterestCompleteness.COMPLETE,
    )


def make_request(
    revision: ParameterStudyRevision,
    state: ParameterStudyRefinementState,
) -> ParameterStudyRefinementRequest:
    """Return one exact proposal-validation predecessor request."""
    return ParameterStudyRefinementRequest(
        revision,
        (make_definition(),),
        (),
        ParameterStudyRefinementIdentity("finite-sequence.v1"),
        ParameterStudyRefinementConfigurationIdentity("finite-sequence.cutoff.v1"),
        state,
        2,
    )


def make_initial_state() -> ParameterStudyRefinementState:
    """Return one empty evaluated-prefix state."""
    return ParameterStudyRefinementState(
        ParameterStudyRefinementStateIdentity("state.initial"), None, ()
    )
