"""Software verification for ``Periodic2DIsolatedBandCampaignDefinition``."""

from dataclasses import FrozenInstanceError, replace

import pytest

from ksdft2effmass.periodic2d.campaign.nbands_1 import (
    Periodic2DIsolatedBandCampaignDefinition,
    Periodic2DIsolatedBandCampaignJsonSerializer,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]


class TestPeriodic2DIsolatedBandCampaignDefinition:
    """Own exact-type, invariant, and immutability evidence for the definition."""

    @pytest.fixture
    def definition(
        self, retained_input: bytes
    ) -> Periodic2DIsolatedBandCampaignDefinition:
        """Decode the retained version-one definition through its public boundary."""
        return Periodic2DIsolatedBandCampaignJsonSerializer().deserialize(
            retained_input
        )

    def test__Periodic2DIsolatedBandCampaignDefinition__construction__retained_controls__are_exact_and_immutable(  # noqa: E501
        self, definition: Periodic2DIsolatedBandCampaignDefinition
    ) -> None:
        """The record retains dimensionless controls without mutable containers."""
        assert definition.plane_wave_cutoffs == (1, 2, 3, 4)
        assert definition.parent_sample_momenta[2] == (0.25, -0.25)
        assert definition.shell_squared_radii[-1] == 98
        with pytest.raises(FrozenInstanceError):
            definition.experiment_id = "changed"  # type: ignore[misc]

    def test__Periodic2DIsolatedBandCampaignDefinition__construction__integer_for_real_control__raises_type_error(  # noqa: E501
        self, definition: Periodic2DIsolatedBandCampaignDefinition
    ) -> None:
        """A built-in integer is not coerced into a documented float control."""
        with pytest.raises(TypeError, match="lattice_period must be a built-in float"):
            replace(definition, lattice_period=6)

    def test__Periodic2DIsolatedBandCampaignDefinition__construction__aliased_momentum_component__raises_type_error(  # noqa: E501
        self, definition: Periodic2DIsolatedBandCampaignDefinition
    ) -> None:
        """Momentum components require exact built-in floats before calculation."""
        with pytest.raises(TypeError, match="components must be built-in floats"):
            replace(
                definition,
                parent_sample_momenta=((0.0, 0.0), (1, 0.0)),
            )
