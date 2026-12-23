"""Synthetic test inputs; construction does not evaluate the algorithm."""

from ksdft2effmass.analysis._parameter_study import (
    ParameterStudyCandidateIdentity,
    ParameterStudyCandidateObservation,
    ParameterStudyObservationCollection,
    ParameterStudyObservationCollectionIdentity,
    ParameterStudyObservationCollectionRequest,
    ParameterStudyObservationReuse,
    ParameterStudyObservationRoleIdentity,
    ParameterStudyRevisionIdentity,
    ParameterStudySourceObservation,
)
from ksdft2effmass.workflows import (
    ArtifactProducerProvenanceIdentity,
    ResultObjectIdentity,
    TaskInstanceIdentity,
)

SUT = ParameterStudyObservationCollection


def make_collection() -> ParameterStudyObservationCollection:
    """Return a valid two-candidate collection with exact per-role reuse."""
    identity = ParameterStudyObservationCollectionIdentity("collection.synthetic")
    canonical = ParameterStudyCandidateIdentity("candidate.canonical")
    alias = ParameterStudyCandidateIdentity("candidate.alias")
    scf_role = ParameterStudyObservationRoleIdentity("scf")
    nscf_role = ParameterStudyObservationRoleIdentity("diagnostic-nscf")
    scf_source = ParameterStudySourceObservation(
        scf_role,
        TaskInstanceIdentity("task.canonical.scf"),
        ResultObjectIdentity("result.canonical.scf"),
        ArtifactProducerProvenanceIdentity("producer.canonical.scf"),
    )
    nscf_source = ParameterStudySourceObservation(
        nscf_role,
        TaskInstanceIdentity("task.canonical.nscf"),
        ResultObjectIdentity("result.canonical.nscf"),
        ArtifactProducerProvenanceIdentity("producer.canonical.nscf"),
    )
    request = ParameterStudyObservationCollectionRequest(
        identity,
        (ParameterStudyRevisionIdentity("revision.synthetic"),),
        (canonical, alias),
        (scf_role, nscf_role),
        (
            ParameterStudyObservationReuse(
                alias, canonical, scf_role, scf_source.task_instance_identity
            ),
            ParameterStudyObservationReuse(
                alias, canonical, nscf_role, nscf_source.task_instance_identity
            ),
        ),
    )
    return SUT(
        identity,
        request,
        (
            ParameterStudyCandidateObservation(canonical, (scf_source, nscf_source)),
            ParameterStudyCandidateObservation(alias, (scf_source, nscf_source)),
        ),
    )
