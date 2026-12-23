r"""Software verification of representation-neutral Kohn--Sham observations.

Evidence profile: routine

Bounded artifact scope: public neutral Kohn--Sham observation package contract.

Facet and represented meaning

The artifact represents ordered finite Kohn--Sham spectral and total-energy values
with explicit units and unavailable metadata states.

Intrinsic and cross-object scope

Intrinsic construction, exact represented state, numeric rejection, immutability,
and public exports are covered; aggregate compatibility is excluded.

VVUQ and scientific exclusions

These tests establish software behavior only, not many-body interpretation,
numerical verification, scientific validation, or uncertainty quantification.
"""

from __future__ import annotations

import pytest

import ksdft2effmass.ksdft as ksdft

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]


class TestKohnShamPackageExports:
    """Verify this neutral observation requirement."""

    def test__init__exports(self) -> None:
        """Evidence ID: SV-KSDFT-001

        Requirement: The neutral package exports only its documented enums and immutable
        observation records.

        Acceptance: ``__all__`` equals the exact architecture-owned inventory.
        """
        assert tuple(ksdft.__all__) == (
            "Availability",
            "EnergyUnit",
            "KohnShamSpectralObservations",
            "TotalEnergyObservation",
        )
