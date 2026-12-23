"""Software verification for ``ReciprocalMeshNeighbor2DRequest``."""

import pytest

from ksdft2effmass.analysis.model_systems import (
    PositiveReciprocalDirection2D,
    ReciprocalMeshNeighbor2DRequest,
)
from ksdft2effmass.solid_state import CenteredUniformReciprocalMesh2D

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]


class TestReciprocalMeshNeighbor2DRequest:
    """Verify this ReciprocalMeshNeighbor2DRequest requirement."""

    def test__ReciprocalMeshNeighbor2DRequest__constructor_rejects_invalid_step(
        self,
    ) -> None:
        """Out-of-range indices and enum-like strings are rejected."""
        mesh = CenteredUniformReciprocalMesh2D((4, 2), "mesh")
        with pytest.raises(ValueError, match="inside"):
            ReciprocalMeshNeighbor2DRequest(
                mesh, (4, 0), PositiveReciprocalDirection2D.FIRST
            )
        with pytest.raises(TypeError, match="direction"):
            ReciprocalMeshNeighbor2DRequest(
                mesh,
                (0, 0),
                "plus_first_reciprocal_vector",  # type: ignore[arg-type]
            )
