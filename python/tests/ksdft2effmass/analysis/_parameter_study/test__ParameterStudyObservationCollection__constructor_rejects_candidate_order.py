"""Software verification of ParameterStudyObservationCollection.

Evidence profile: routine

Scope: constructor rejects candidate order.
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

    def test__ParameterStudyObservationCollection__constructor_rejects_candidate_order(
        self,
    ) -> None:
        """Evidence ID: SV-PARAMETER-STUDY-OBSERVATIONS-002

        Requirement: Candidate observations follow exact request order.

        Acceptance: Reversing otherwise complete candidate observations raises
        ``ValueError`` and produces no collection.
        """
        collection = make_collection()

        with pytest.raises(ValueError, match="request order"):
            SUT(
                collection.identity,
                collection.request,
                tuple(reversed(collection.candidate_observations)),
            )
