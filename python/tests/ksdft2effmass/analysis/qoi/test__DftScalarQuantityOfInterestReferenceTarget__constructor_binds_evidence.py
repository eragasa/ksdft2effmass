"""Software verification of scalar QoI contracts.

Evidence profile: routine

Bind a synthetic calculated value to its DFT evidence identities.
No calculator or evaluator runs; all observations and identities are synthetic.
"""

import pytest

from ksdft2effmass.analysis.qoi import (
    DftReferenceCalculationIdentity,
    DftReferenceCalculatorIdentity,
    DftReferenceMethodIdentity,
    DftScalarQuantityOfInterestReferenceTarget,
)
from ksdft2effmass.workflows import (
    ArtifactManifestIdentity,
    ArtifactProducerProvenanceIdentity,
    ResultObjectIdentity,
)

from .resources.reference_target_cases import (
    make_definition,
    make_evaluation,
    make_target,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = DftScalarQuantityOfInterestReferenceTarget


class TestDftScalarQuantityOfInterestReferenceTarget:
    """Bind a synthetic calculated value to its DFT evidence identities."""

    def test__DftScalarQuantityOfInterestReferenceTarget__constructor_binds_evidence(
        self,
    ) -> None:
        """Evidence ID: SV-QOI-REFERENCE-002

        Bind a synthetic calculated value to its DFT evidence identities.
        """
        target = make_target()

        assert target.evaluation == make_evaluation()
        assert target.quantity == make_definition()
        assert target.value == -4.63
        assert target.unit == "electron_volt_per_atom"
        assert target.calculation_identity == DftReferenceCalculationIdentity(
            "calculation.silicon.reference.v1"
        )
        assert target.calculator_identity == DftReferenceCalculatorIdentity(
            "quantum-espresso.7.5"
        )
        assert target.method_identity == DftReferenceMethodIdentity(
            "dft-method.silicon.reference.v1"
        )
        assert target.source_result_identity == ResultObjectIdentity(
            "result.silicon.reference.v1"
        )
        assert target.source_provenance_identity == ArtifactProducerProvenanceIdentity(
            "provenance.silicon.reference.v1"
        )
        assert target.source_artifact_manifest_identity == ArtifactManifestIdentity(
            "manifest.silicon.reference.v1"
        )
        assert tuple(
            item.value for item in target.source_artifact_entry_identities
        ) == (
            "entry.qe-output",
            "entry.qe-schema",
        )
        assert target.parent_model_assessment_identity != (
            target.numerical_error_assessment_identity
        )
