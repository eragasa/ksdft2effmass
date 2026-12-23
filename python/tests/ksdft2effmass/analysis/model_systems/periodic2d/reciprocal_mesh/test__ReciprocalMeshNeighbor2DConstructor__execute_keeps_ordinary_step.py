"""Software verification for ``ReciprocalMeshNeighbor2DConstructor``."""

import pytest

from ksdft2effmass.analysis.model_systems import (
    PositiveReciprocalDirection2D,
    ReciprocalMeshNeighbor2DConstructor,
    ReciprocalMeshNeighbor2DRequest,
)
from ksdft2effmass.solid_state import CenteredUniformReciprocalMesh2D

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]


class TestReciprocalMeshNeighbor2DConstructor:
    """Verify this ReciprocalMeshNeighbor2DConstructor requirement."""

    def test__ReciprocalMeshNeighbor2DConstructor__execute_keeps_ordinary_step(
        self,
    ) -> None:
        """An interior first-direction step advances without reciprocal translation."""
        mesh = CenteredUniformReciprocalMesh2D((4, 2), "mesh")
        request = ReciprocalMeshNeighbor2DRequest(
            mesh, (1, 0), PositiveReciprocalDirection2D.FIRST
        )

        result = ReciprocalMeshNeighbor2DConstructor().execute(request)

        assert result.neighbor_index == (2, 0)
        assert result.reciprocal_translation == (0, 0)
        assert not result.sewing_required
