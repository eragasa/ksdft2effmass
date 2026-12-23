"""Verify removal of the retired analysis-owned reciprocal-mesh route."""

import pytest

import ksdft2effmass.analysis.model_systems as model_systems
import ksdft2effmass.analysis.model_systems.periodic2d as periodic2d
from ksdft2effmass.analysis.model_systems.periodic2d import reciprocal_mesh

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]


class TestRetiredReciprocalMeshImports:
    """Keep the moved mesh out of its former analysis import routes."""

    def test__integration__retired_reciprocal_mesh_imports(self) -> None:
        """The old module and package routes do not re-export the moved DataObject."""
        name = "CenteredUniformReciprocalMesh2D"

        assert name not in model_systems.__all__
        assert not hasattr(model_systems, name)
        assert name not in periodic2d.__all__
        assert not hasattr(periodic2d, name)
        assert not hasattr(reciprocal_mesh, name)
