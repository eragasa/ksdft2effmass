"""Software verification of the calculator and DFT package roots.

Evidence profile: routine

Bounded artifact scope: absence of backend-specific exports and the retired probe.

Facet and represented meaning

The neutral package roots do not expose backend-specific records or an alias to
``ksdft2effmass.calculators._dft``.

VVUQ and scientific exclusions

This checks import topology, not calculator execution or scientific adequacy.
"""

import importlib.util

import pytest

import ksdft2effmass.calculators as calculators
import ksdft2effmass.calculators.dft as dft

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]


class TestCalculatorPublicApi:
    """Own the coupled calculator and DFT package-root exclusions."""

    def test_public_api__package__keeps_retired_backend_specific_probe_absent(
        self,
    ) -> None:
        """Evidence ID: SV-CALCULATOR-VERIFY-008

        Requirement: Calculator and DFT package roots expose no backend-specific
        native records or compatibility aliases for the retired ``calculators._dft``
        probe.

        Acceptance: Both roots declare no export inventory, representative QE and
        ABINIT names are absent, and Python cannot resolve the retired probe module.
        """
        prohibited = (
            "AbinitScfInput",
            "DftCalculator",
            "QuantumEspressoScfInput",
            "SimulationInputIdentity",
        )

        assert not hasattr(calculators, "__all__")
        assert not hasattr(dft, "__all__")
        assert all(not hasattr(calculators, name) for name in prohibited)
        assert all(not hasattr(dft, name) for name in prohibited)
        assert importlib.util.find_spec("ksdft2effmass.calculators._dft") is None
