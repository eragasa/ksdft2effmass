"""Synthetic test inputs; construction does not evaluate the algorithm."""

from ksdft2effmass.analysis._parameter_study import (
    FiniteSequenceParameterStudyRefiner,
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

SUT = FiniteSequenceParameterStudyRefiner


def make_revision(
    values: tuple[float, ...] = (30.0, 36.0, 42.0),
) -> ParameterStudyRevision:
    """Return one fixed-subject synthetic cutoff revision."""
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
        for index, value in enumerate(values)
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
    """Return the synthetic QoI and normalized observation requirement."""
    return QuantityOfInterestDefinition(
        QuantityOfInterestIdentity("total-energy-per-atom"),
        (NormalizedObservationRequirementIdentity("normalized.total-energy"),),
        QuantityOfInterestCompleteness.COMPLETE,
    )


def make_state(
    considered: tuple[ParameterStudyCandidateIdentity, ...] = (),
) -> ParameterStudyRefinementState:
    """Return one immutable synthetic refinement state."""
    suffix = ".".join(item.value for item in considered) or "initial"
    return ParameterStudyRefinementState(
        ParameterStudyRefinementStateIdentity(f"state.{suffix}"),
        None,
        considered,
    )


def make_request(
    revision: ParameterStudyRevision,
    state: ParameterStudyRefinementState,
    budget: int,
) -> ParameterStudyRefinementRequest:
    """Return one exact request without completed evaluations."""
    return ParameterStudyRefinementRequest(
        revision,
        (make_definition(),),
        (),
        ParameterStudyRefinementIdentity("finite-sequence.v1"),
        ParameterStudyRefinementConfigurationIdentity("finite-sequence.cutoff.v1"),
        state,
        budget,
    )


def make_refiner() -> FiniteSequenceParameterStudyRefiner:
    """Return the explicitly configured system under test."""
    return SUT(
        ParameterStudyRefinementIdentity("finite-sequence.v1"),
        ParameterStudyRefinementConfigurationIdentity("finite-sequence.cutoff.v1"),
    )
