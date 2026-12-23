"""Software verification of caller-aligned band comparison.

Evidence profile: routine

Bounded artifact scope: Report all thirteen incompatibilities in the declared order.
"""

from dataclasses import replace

import pytest

from ksdft2effmass.analysis.band_comparison import (
    BandEnergyUnit,
    BandStructureComparator,
    BandStructureComparisonIssueCode,
    BandStructureComparisonOutcome,
    DftBackend,
)

from .resources.synthetic_band_inputs import make_observation, make_specification

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]
SUT = BandStructureComparator


class TestBandStructureComparator:
    """Report all thirteen incompatibilities in the declared order."""

    def test__BandStructureComparator__execute_orders_incompatibility_findings(
        self,
    ) -> None:
        """Evidence ID: SV-BAND-COMPARISON-003

        The synthetic inputs fail every admission check. Their ordered issue
        codes and absent numerical fields define the expected rejection.
        """
        left = replace(
            make_observation("left", DftBackend.QUANTUM_ESPRESSO, None),
            system_identity="left-system",
            scf_to_fixed_density_bands=False,
            path_topology=("L",),
            point_count=1,
            band_count=1,
            coordinate_convention="left coordinates",
            comparison_grid_identity="left-grid",
            lattice_parameter_bohr=9.0,
            wavefunction_cutoff_hartree=8.0,
            pseudopotential_alignment_identity=None,
            energy_unit=BandEnergyUnit.ELECTRON_VOLT,
            energy_alignment_identity=None,
        )
        right = replace(
            make_observation("right", DftBackend.ABINIT, None),
            system_identity="right-system",
            scf_to_fixed_density_bands=False,
            path_topology=("X",),
            point_count=2,
            band_count=3,
            coordinate_convention="right coordinates",
            comparison_grid_identity="right-grid",
            lattice_parameter_bohr=11.0,
            wavefunction_cutoff_hartree=10.0,
            pseudopotential_alignment_identity=None,
            energy_unit=BandEnergyUnit.ELECTRON_VOLT,
            energy_alignment_identity=None,
        )

        result = BandStructureComparator().execute(left, right, make_specification())

        assert result.outcome is BandStructureComparisonOutcome.REJECTED
        assert result.workflow_structure_compatible is False
        assert tuple(issue.code for issue in result.issues) == (
            BandStructureComparisonIssueCode.SYSTEM_MISMATCH,
            BandStructureComparisonIssueCode.WORKFLOW_TOPOLOGY_MISMATCH,
            BandStructureComparisonIssueCode.PATH_TOPOLOGY_MISMATCH,
            BandStructureComparisonIssueCode.BAND_COUNT_MISMATCH,
            BandStructureComparisonIssueCode.POINT_COUNT_MISMATCH,
            BandStructureComparisonIssueCode.COORDINATE_CONVENTION_MISMATCH,
            BandStructureComparisonIssueCode.COMPARISON_GRID_MISMATCH,
            BandStructureComparisonIssueCode.LATTICE_PARAMETER_MISMATCH,
            BandStructureComparisonIssueCode.WAVEFUNCTION_CUTOFF_MISMATCH,
            BandStructureComparisonIssueCode.PSEUDOPOTENTIAL_ALIGNMENT_MISSING,
            BandStructureComparisonIssueCode.ENERGY_UNIT_MISMATCH,
            BandStructureComparisonIssueCode.ENERGY_ALIGNMENT_MISSING,
            BandStructureComparisonIssueCode.COMPLETE_SPECTRUM_UNAVAILABLE,
        )
        assert result.maximum_absolute_difference_hartree is None
        assert result.within_eigenvalue_tolerance is None
