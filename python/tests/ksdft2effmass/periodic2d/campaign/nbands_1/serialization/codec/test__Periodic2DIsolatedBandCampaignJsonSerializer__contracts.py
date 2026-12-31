"""Software verification for periodic2d isolated-band input serialization."""

import pytest

from ksdft2effmass.periodic2d.campaign.nbands_1 import (
    Periodic2DIsolatedBandCampaignJsonSerializer,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]


class TestPeriodic2DIsolatedBandCampaignJsonSerializer:
    """Own strict decoding and deterministic canonical encoding evidence."""

    def test__Periodic2DIsolatedBandCampaignJsonSerializer__deserialize_serialize__retained_input__round_trips_semantically(  # noqa: E501
        self, retained_input: bytes
    ) -> None:
        """Every retained control survives deterministic canonical reconstruction."""
        serializer = Periodic2DIsolatedBandCampaignJsonSerializer()
        definition = serializer.deserialize(retained_input)

        encoded = serializer.serialize(definition)
        reconstructed = serializer.deserialize(encoded)

        assert encoded == serializer.serialize(definition)
        assert encoded.endswith(b"\n")
        assert reconstructed == definition
        assert reconstructed.coupling_sequence == (0.0, 0.05, 0.15, 0.3)
        assert reconstructed.finite_difference_points == (9, 13, 17, 25)

    def test__Periodic2DIsolatedBandCampaignJsonSerializer__deserialize__duplicate_key__raises_value_error(  # noqa: E501
        self,
    ) -> None:
        """Duplicate object members fail before a partial record can be returned."""
        with pytest.raises(ValueError, match="duplicate JSON key"):
            Periodic2DIsolatedBandCampaignJsonSerializer().deserialize(
                b'{"schema_version":1,"schema_version":1}'
            )

    def test__Periodic2DIsolatedBandCampaignJsonSerializer__deserialize__integer_float_field__raises_type_error(  # noqa: E501
        self, retained_input: bytes
    ) -> None:
        """Integer syntax is not coerced into a documented floating-point control."""
        payload = retained_input.replace(b"6.283185307179586", b"6", 1)

        with pytest.raises(TypeError, match="JSON floating-point number"):
            Periodic2DIsolatedBandCampaignJsonSerializer().deserialize(payload)

    def test__Periodic2DIsolatedBandCampaignJsonSerializer__deserialize__extra_nested_field__raises_value_error(  # noqa: E501
        self, retained_input: bytes
    ) -> None:
        """Nested objects are closed rather than silently discarding unknown data."""
        marker = b'"chern_integer_defect": 1e-10'
        payload = retained_input.replace(
            marker,
            marker + b',\n    "unknown": 0.0',
            1,
        )

        with pytest.raises(ValueError, match="fields must match schema version one"):
            Periodic2DIsolatedBandCampaignJsonSerializer().deserialize(payload)
