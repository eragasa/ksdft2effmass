"""Software verification of ParameterStudyObservationCollection.

Evidence profile: routine

Scope: constructor rejects reused result.
"""

from dataclasses import replace

import pytest

from ksdft2effmass.analysis._parameter_study import (
    ParameterStudyObservationCollection,
)
from ksdft2effmass.workflows import (
    ResultObjectIdentity,
)

from .resources.observation_collection_cases import (
    make_collection,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = ParameterStudyObservationCollection


class TestParameterStudyObservationCollection:
    """Own this ParameterStudyObservationCollection requirement."""

    def test__ParameterStudyObservationCollection__constructor_rejects_reused_result(
        self,
    ) -> None:
        """Evidence ID: SV-PARAMETER-STUDY-OBSERVATIONS-004

        Requirement: Reuse means equality of the complete per-role source observation,
        not nominal candidate or Task similarity.

        Acceptance: Replacing an alias AbstractResultObject identity raises
        ``ValueError``.
        """
        collection = make_collection()
        alias = collection.candidate_observations[1]
        drifted_source = replace(
            alias.sources[0],
            result_object_identity=ResultObjectIdentity("result.drift"),
        )
        drifted_alias = replace(alias, sources=(drifted_source, alias.sources[1]))

        with pytest.raises(ValueError, match="canonical source observation"):
            SUT(
                collection.identity,
                collection.request,
                (collection.candidate_observations[0], drifted_alias),
            )
