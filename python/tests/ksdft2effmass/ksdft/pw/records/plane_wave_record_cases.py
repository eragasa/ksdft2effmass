"""Synthetic plane-wave record used by the validator requirements."""

from __future__ import annotations

import math

from ksdft2effmass.electronic_structure import (
    KPointSampling,
    KPointWeightNormalization,
)
from ksdft2effmass.ksdft import (
    Availability,
    EnergyUnit,
    KohnShamSpectralObservations,
    TotalEnergyObservation,
)
from ksdft2effmass.ksdft.pw import (
    ArtifactProvenance,
    KohnShamPlaneWaveCalculationRecord,
    PlaneWaveMetadataAvailability,
    PlaneWaveRepresentationMetadata,
)
from ksdft2effmass.structures.periodic import (
    AtomicSpecies,
    CoordinateConvention,
    DirectLattice,
    InverseLengthUnit,
    LengthUnit,
    PeriodicSite,
    PeriodicStructure,
    PhysicalDimension,
    ReciprocalLattice,
    ReciprocalScaleConvention,
    UnitSystem,
)


def make_record() -> KohnShamPlaneWaveCalculationRecord:
    """Return one compatible aggregate record; this helper owns no identifier.

    Evidence ID: Helper owns no identifier.

    Requirement: Support validator tests without an independent evidence claim.

    Acceptance: Return independently valid components with one matching sample.
    """
    direct = DirectLattice(
        ((2.0, 0.0, 0.0), (0.0, 2.0, 0.0), (0.0, 0.0, 2.0)),
        UnitSystem.HARTREE_ATOMIC,
        PhysicalDimension.LENGTH,
        LengthUnit.BOHR,
        CoordinateConvention.CARTESIAN,
        "source order",
    )
    species = AtomicSpecies(
        "Si", 28.085, PhysicalDimension.MASS, "unified_atomic_mass_unit", "Si.upf"
    )
    site = PeriodicSite(
        1,
        "Si",
        (0.0, 0.0, 0.0),
        CoordinateConvention.CARTESIAN,
        PhysicalDimension.LENGTH,
        LengthUnit.BOHR,
    )
    reciprocal = ReciprocalLattice(
        ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)),
        PhysicalDimension.DIMENSIONLESS,
        CoordinateConvention.CARTESIAN,
        ReciprocalScaleConvention.TWO_PI_OVER_ALAT,
        2.0,
        LengthUnit.BOHR,
        True,
        ((math.pi, 0.0, 0.0), (0.0, math.pi, 0.0), (0.0, 0.0, math.pi)),
        PhysicalDimension.INVERSE_LENGTH,
        InverseLengthUnit.PER_BOHR,
        CoordinateConvention.CARTESIAN,
    )
    sampling = KPointSampling(
        ((0.0, 0.0, 0.0),),
        PhysicalDimension.DIMENSIONLESS,
        CoordinateConvention.CARTESIAN,
        ReciprocalScaleConvention.TWO_PI_OVER_ALAT,
        2.0,
        LengthUnit.BOHR,
        True,
        ((0.0, 0.0, 0.0),),
        PhysicalDimension.INVERSE_LENGTH,
        InverseLengthUnit.PER_BOHR,
        (2.0,),
        KPointWeightNormalization.SUM_TO_TWO,
    )
    spectrum = KohnShamSpectralObservations(
        ((-0.5,),),
        EnergyUnit.HARTREE,
        ((1.0,),),
        1,
        Availability.NO_SPIN_RESOLVED_ARRAYS,
        Availability.NOT_REPRESENTED,
    )
    return KohnShamPlaneWaveCalculationRecord(
        1,
        PeriodicStructure(direct, (species,), (site,)),
        reciprocal,
        sampling,
        spectrum,
        TotalEnergyObservation(-1.0, EnergyUnit.HARTREE, Availability.NOT_REPRESENTED),
        PlaneWaveRepresentationMetadata(
            "plane_wave",
            (2, 2, 2),
            (2, 2, 2),
            (2, 2, 2),
            PlaneWaveMetadataAvailability.NOT_REPRESENTED,
            PlaneWaveMetadataAvailability.NO_RETAINED_SUBSPACE,
            PlaneWaveMetadataAvailability.NOT_REPRESENTED,
            PlaneWaveMetadataAvailability.NOT_REPRESENTED,
        ),
        ArtifactProvenance(
            "/source.xml", "a" * 64, 1, "QEXSD", "1", "PWSCF", "7.2", "test"
        ),
        0,
    )
