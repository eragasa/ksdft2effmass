"""Software verification of ParameterStudyObservationCollection.

Evidence profile: routine

Scope: constructor rejects role order.
"""

from dataclasses import replace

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

    def test__ParameterStudyObservationCollection__constructor_rejects_role_order(
        self,
    ) -> None:
        """Evidence ID: SV-PARAMETER-STUDY-OBSERVATIONS-003

        Requirement: Every candidate source tuple follows exact request role order.

        Acceptance: Reversing one candidate's sources raises ``ValueError``.
        """
        collection = make_collection()
        first = collection.candidate_observations[0]
        drifted = replace(first, sources=tuple(reversed(first.sources)))

        with pytest.raises(ValueError, match="role order"):
            SUT(
                collection.identity,
                collection.request,
                (drifted, collection.candidate_observations[1]),
            )
