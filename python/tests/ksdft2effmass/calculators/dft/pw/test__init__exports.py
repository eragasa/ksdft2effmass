"""Software verification of the public plane-wave calculator package.

Evidence profile: routine

Bounded artifact scope: exact exports from the canonical plane-wave package.

Facet and represented meaning

The public import surface exposes the backend-neutral contracts, not the retired
calculator Protocol.

VVUQ and scientific exclusions

This checks import topology, not calculator execution or scientific adequacy.
"""

import pytest

import ksdft2effmass.calculators.dft.pw as plane_wave

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]


class TestCalculatorPublicApi:
    """Own the public plane-wave package export inventory."""

    def test_public_api__package__exports_exact_plane_wave_contracts(self) -> None:
        """Evidence ID: SV-CALCULATOR-VERIFY-006

        Requirement: The canonical plane-wave package exports exactly the accepted
        backend-neutral specification, binding, compilation-result, and calculator
        port names.

        Acceptance: ``__all__`` equals the explicit contract inventory and every name
        resolves to an object defined beneath the calculator package.
        """
        expected = (
            "PlaneWaveBackendBinding",
            "PlaneWaveBackendBindingIdentity",
            "PlaneWaveBackendCompilationCompiled",
            "PlaneWaveBackendCompilationFailure",
            "PlaneWaveBackendCompilationFailureCode",
            "PlaneWaveBackendCompilationOutcome",
            "PlaneWaveBackendCompilationResult",
            "PlaneWaveBackendIdentity",
            "PlaneWaveBackendSupplement",
            "PlaneWaveBackendSupplementIdentity",
            "AbstractPlaneWaveCalculator",
            "PlaneWaveEnergyCutoff",
            "PlaneWaveNativeConfigurationIdentity",
            "PlaneWaveObservationRequirementIdentity",
            "PlaneWavePhysicalModelIdentity",
            "PlaneWaveReciprocalMesh",
            "PlaneWaveSimulationSpecification",
            "PlaneWaveSimulationSpecificationIdentity",
        )

        assert tuple(plane_wave.__all__) == expected
        assert all(hasattr(plane_wave, name) for name in expected)
        assert not hasattr(plane_wave, "PlaneWaveCalculator")
        defining_modules = tuple(
            getattr(getattr(plane_wave, name), "__module__", "") for name in expected
        )
        assert all(
            module.startswith("ksdft2effmass.calculators.dft.pw")
            for module in defining_modules
        )
