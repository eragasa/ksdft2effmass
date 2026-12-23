"""Software verification of scalar QoI contracts.

Evidence profile: routine

Preserve definition metadata and ordered requirements.
No calculator or evaluator runs; all observations and identities are synthetic.
"""

from dataclasses import FrozenInstanceError, replace

import pytest

from ksdft2effmass.analysis.qoi import (
    QuantityOfInterestCompleteness,
    QuantityOfInterestConventionIdentity,
    QuantityOfInterestEvaluatorIdentity,
    QuantityOfInterestIdentity,
    QuantityOfInterestStateSpaceIdentity,
    QuantityOfInterestSubjectIdentity,
    ScalarQuantityOfInterestDefinition,
)

from .resources.reference_target_cases import make_definition

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = ScalarQuantityOfInterestDefinition


class TestScalarQuantityOfInterestDefinition:
    """Preserve definition metadata and ordered requirements."""

    def test__ScalarQuantityOfInterestDefinition__constructor_preserves_qoi_fields(
        self,
    ) -> None:
        """Evidence ID: SV-QOI-REFERENCE-001

        Preserve definition metadata and ordered requirements.
        """
        definition = make_definition()

        assert definition.identity == QuantityOfInterestIdentity(
            "cohesive-energy-per-atom"
        )
        assert definition.subject_identity == QuantityOfInterestSubjectIdentity(
            "silicon.bulk.cell.1"
        )
        assert definition.state_space_identity == QuantityOfInterestStateSpaceIdentity(
            "silicon.bulk.ground-state"
        )
        assert definition.convention_identity == QuantityOfInterestConventionIdentity(
            "cohesive-energy.reference.v1"
        )
        assert definition.evaluator_identity == QuantityOfInterestEvaluatorIdentity(
            "cohesive-energy-evaluator.v1"
        )
        assert tuple(
            item.value for item in definition.observation_requirement_identities
        ) == (
            "total-energy",
            "isolated-atom-energies",
            "atom-counts",
        )
        assert definition.completeness is QuantityOfInterestCompleteness.COMPLETE
        assert definition.unit == "electron_volt_per_atom"
        assert (
            replace(definition, state_space_identity=None).state_space_identity is None
        )
        with pytest.raises(FrozenInstanceError):
            definition.unit = "rydberg_per_atom"  # type: ignore[misc]
