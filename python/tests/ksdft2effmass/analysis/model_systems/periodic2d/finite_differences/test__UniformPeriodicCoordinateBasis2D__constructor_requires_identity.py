"""Software verification of uniform periodic coordinate-basis construction.

The synthetic inputs establish strict public scalar boundaries, grid ordering, and
binary64 spacing failure behavior. They do not establish continuum completeness,
quadrature accuracy, scientific validation, uncertainty quantification, or acceptance.
"""

import numpy as np
import pytest

from ksdft2effmass.analysis.model_systems import UniformPeriodicCoordinateBasis2D

pytestmark = [pytest.mark.unit, pytest.mark.software_verification]


class TestUniformPeriodicCoordinateBasis2D:
    """Verify this UniformPeriodicCoordinateBasis2D requirement."""

    def test__UniformPeriodicCoordinateBasis2D__constructor_requires_identity(
        self,
    ) -> None:
        """Basis identity is explicit and cannot be inferred from grid dimensions."""
        with pytest.raises(TypeError, match="basis_identifier"):
            UniformPeriodicCoordinateBasis2D(
                2.0 * np.pi,
                5,
                1,  # type: ignore[arg-type]
            )
        with pytest.raises(ValueError, match="nonempty"):
            UniformPeriodicCoordinateBasis2D(2.0 * np.pi, 5, "")
