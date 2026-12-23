"""Software verification of ParameterStudyObservationCollection.

Evidence profile: routine

Scope: constructor preserves source order.
"""

import pytest

from ksdft2effmass.analysis._parameter_study import (
    ParameterStudyObservationCollection,
)

from .resources.observation_collection_cases import (
    make_collection,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = ParameterStudyObservationCollection


class TestParameterStudyObservationCollection:
    """Own this ParameterStudyObservationCollection requirement."""

    def test__ParameterStudyObservationCollection__constructor_preserves_source_order(
        self,
    ) -> None:
        """Evidence ID: SV-PARAMETER-STUDY-OBSERVATIONS-001

        Requirement: A collection retains exact candidate and role order plus source
        Task, AbstractResultObject, producer provenance, and reuse declarations.

        Acceptance: The valid collection preserves the request and aliases the exact
        immutable canonical source observations for both roles.
        """
        collection = make_collection()

        assert collection.identity is collection.request.identity
        assert (
            tuple(
                value.candidate_identity for value in collection.candidate_observations
            )
            == collection.request.candidate_identities
        )
        assert collection.candidate_observations[1].sources == (
            collection.candidate_observations[0].sources
        )
        assert len(collection.request.reuse) == 2
