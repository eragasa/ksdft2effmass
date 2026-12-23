"""Supply synthetic metadata and arrays without doing any comparison."""

from ksdft2effmass.analysis.band_comparison import (
    BandComparisonSpecification,
    BandEnergyUnit,
    BandStructureObservation,
    BandStructureObservationIdentity,
    DftBackend,
)

_PSEUDO_SHA256 = "a" * 64


def make_observation(
    identity: str,
    backend: DftBackend,
    eigenvalues: tuple[tuple[float, ...], ...] | None,
) -> BandStructureObservation:
    """Build an observation with supplied synthetic eigenvalues."""
    return BandStructureObservation(
        BandStructureObservationIdentity(identity),
        f"{identity}:source",
        backend,
        "synthetic-system",
        True,
        ("L", "Gamma", "X"),
        2,
        2,
        "normalized reduced coordinates",
        "synthetic-grid-v1",
        10.0,
        9.0,
        _PSEUDO_SHA256,
        "synthetic-pseudopotential-alignment-v1",
        BandEnergyUnit.HARTREE,
        "synthetic aligned zero",
        "synthetic-energy-alignment-v1",
        f"{identity}:spectrum",
        eigenvalues,
    )


def make_specification() -> BandComparisonSpecification:
    """Return the explicit synthetic admission and tolerance policy."""
    return BandComparisonSpecification(
        "synthetic-system",
        ("L", "Gamma", "X"),
        2,
        BandEnergyUnit.HARTREE,
        "synthetic-grid-v1",
        "synthetic-pseudopotential-alignment-v1",
        "synthetic-energy-alignment-v1",
        0.0,
        0.0,
        0.01,
    )
