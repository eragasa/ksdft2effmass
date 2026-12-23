"""Software verification for ``ReciprocalMeshNeighbor2DResult``."""

import pytest

from ksdft2effmass.analysis.model_systems import (
    PositiveReciprocalDirection2D,
    ReciprocalMeshNeighbor2DRequest,
    ReciprocalMeshNeighbor2DResult,
)
from ksdft2effmass.solid_state import CenteredUniformReciprocalMesh2D

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]


class TestReciprocalMeshNeighbor2DResult:
    """Verify this ReciprocalMeshNeighbor2DResult requirement."""

    @staticmethod
    def request() -> ReciprocalMeshNeighbor2DRequest:
        """Return a boundary-crossing request for result tests."""
        return ReciprocalMeshNeighbor2DRequest(
            CenteredUniformReciprocalMesh2D((4, 2), "mesh"),
            (3, 1),
            PositiveReciprocalDirection2D.FIRST,
        )

    def test__ReciprocalMeshNeighbor2DResult__constructor_rejects_forged_shift(
        self,
    ) -> None:
        """A wrapped neighbor cannot omit its reciprocal translation."""
        with pytest.raises(ValueError, match="translation"):
            ReciprocalMeshNeighbor2DResult(self.request(), (0, 1), (0, 0))
