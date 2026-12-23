"""Software verification of scalar QoI contracts.

Evidence profile: routine

Reject empty or invalid requirements and unit metadata.
No calculator or evaluator runs; all observations and identities are synthetic.
"""

from dataclasses import replace

import pytest

from ksdft2effmass.analysis.qoi import (
    NormalizedObservationRequirementIdentity,
    ScalarQuantityOfInterestDefinition,
)

from .resources.reference_target_cases import make_definition

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = ScalarQuantityOfInterestDefinition


class TestScalarQuantityOfInterestDefinition:
    """Reject empty or invalid requirements and unit metadata."""

    def test__ScalarQuantityOfInterestDefinition__constructor_rejects_invalid_metadata(
        self,
    ) -> None:
        """Evidence ID: SV-QOI-REFERENCE-003

        Reject empty or invalid requirements and unit metadata.
        """
        definition = make_definition()
        requirement = NormalizedObservationRequirementIdentity("total-energy")

        with pytest.raises(ValueError, match="must not be empty"):
            replace(definition, observation_requirement_identities=())
        with pytest.raises(ValueError, match="must be unique"):
            replace(
                definition,
                observation_requirement_identities=(requirement, requirement),
            )
        with pytest.raises(TypeError, match="must be a tuple"):
            replace(
                definition,
                observation_requirement_identities=[requirement],  # type: ignore[arg-type]
            )
        with pytest.raises(ValueError, match="unit must not be empty"):
            replace(definition, unit="")
