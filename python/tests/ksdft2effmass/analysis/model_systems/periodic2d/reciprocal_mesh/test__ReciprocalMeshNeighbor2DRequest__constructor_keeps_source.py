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

    def test__ReciprocalMeshNeighbor2DRequest__constructor_keeps_source(self) -> None:
        """An in-range source index and enum direction are retained exactly."""
        mesh = CenteredUniformReciprocalMesh2D((4, 2), "mesh")
        request = ReciprocalMeshNeighbor2DRequest(
            mesh, (3, 1), PositiveReciprocalDirection2D.SECOND
        )

        assert request.mesh is mesh
        assert request.point_index == (3, 1)
        assert request.direction is PositiveReciprocalDirection2D.SECOND
