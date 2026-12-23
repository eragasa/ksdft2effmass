"""Software verification of HarmonicOscillatorParameters.

Evidence profile: routine

Scope: constructor checks units.
"""

from dataclasses import FrozenInstanceError

import pytest

from ksdft2effmass.analysis.model_systems.harmonic_oscillator import (
    HarmonicOscillatorNondimensionalizer,
    HarmonicOscillatorParameters,
    PhysicalUnit,
    ScalarQuantity,
    Unitless,
)

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = HarmonicOscillatorParameters


class TestHarmonicOscillatorParameters:
    """Own this HarmonicOscillatorParameters requirement."""

    def test__HarmonicOscillatorParameters__constructor_checks_units(self) -> None:
        """Evidence ID: SV-MODEL-SYSTEM-HO-002

        Requirement: Parameters are positive immutable quantities that are either all
        Unitless under explicit nondimensionalization or carry compatible action,
        mass, and inverse-time dimensions.

        Acceptance: The normalized record has one Unitless oscillator length; mixed
        unit modes, wrong physical dimensions, and nonpositive values are rejected;
        field assignment raises FrozenInstanceError.
        """
        parameters = HarmonicOscillatorNondimensionalizer().execute(1.0, 1.0, 1.0)

        assert parameters.oscillator_length == ScalarQuantity(1.0, Unitless())
        physical = HarmonicOscillatorParameters(
            hbar=ScalarQuantity(1.0, PhysicalUnit("joule * second")),
            mass=ScalarQuantity(1.0, PhysicalUnit("kilogram")),
            omega=ScalarQuantity(1.0, PhysicalUnit("1 / second")),
        )
        assert physical.oscillator_length == ScalarQuantity(1.0, PhysicalUnit("meter"))
        with pytest.raises(ValueError, match="must not mix"):
            HarmonicOscillatorParameters(
                hbar=ScalarQuantity(1.0, PhysicalUnit("joule * second")),
                mass=ScalarQuantity(1.0, Unitless()),
                omega=ScalarQuantity(1.0, Unitless()),
            )
        with pytest.raises(ValueError, match="hbar has incompatible"):
            HarmonicOscillatorParameters(
                hbar=ScalarQuantity(1.0, PhysicalUnit("meter")),
                mass=ScalarQuantity(1.0, PhysicalUnit("kilogram")),
                omega=ScalarQuantity(1.0, PhysicalUnit("1 / second")),
            )
        with pytest.raises(ValueError, match="hbar must be positive"):
            HarmonicOscillatorParameters(
                hbar=ScalarQuantity(0.0, Unitless()),
                mass=ScalarQuantity(1.0, Unitless()),
                omega=ScalarQuantity(1.0, Unitless()),
            )
        with pytest.raises(FrozenInstanceError):
            parameters.mass = ScalarQuantity(2.0, Unitless())  # type: ignore[misc]
