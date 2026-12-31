"""Software verification of the Si radial-channel verifier's UPF identity.

Construction binds an expected byte count and digest without reading files.
It does not establish that any of the historical occurrences match.
"""

from __future__ import annotations

import pytest
from common_space.diagnostics.pseudopotential_radial_channels import (
    SiliconPseudopotentialRadialChannelVerifier,
)

pytestmark: list[pytest.MarkDecorator] = [
    pytest.mark.unit,
    pytest.mark.software_verification,
]


class TestSiliconPseudopotentialRadialChannelVerifier:
    """Check the S1 defaults and reject invalid identity fields at construction."""

    def test__SiliconPseudopotentialRadialChannelVerifier__init__binds_s1_identity(
        self,
    ) -> None:
        """Compare defaults with the S1 run/ entry in external-artifact-inventory.json."""
        inventory_verifier: SiliconPseudopotentialRadialChannelVerifier = (
            SiliconPseudopotentialRadialChannelVerifier()
        )
        assert (inventory_verifier.byte_size, inventory_verifier.sha256) == (
            1_299_382,
            "ae3aefd0811f9499dbc4a72f1f9ae02ef4fc7f3568bf6f559b68668719c69e2b",
        )

    @pytest.mark.parametrize(
        argnames="byte_count",
        argvalues=[
            pytest.param(True, id="boolean-is-not-a-size"),
            pytest.param(0, id="empty-file"),
            pytest.param(-1, id="negative-size"),
        ],
    )
    def test__SiliconPseudopotentialRadialChannelVerifier__init__rejects_invalid_size(
        self, *, byte_count: int
    ) -> None:
        """Reject invalid sizes at construction without consulting storage.

        Parameters
        ----------
        byte_count : int
            A nonpositive integer or a boolean masquerading as an integer.
        """
        with pytest.raises(
            expected_exception=ValueError, match="positive integer byte count"
        ):
            SiliconPseudopotentialRadialChannelVerifier(byte_size=byte_count)

    def test__SiliconPseudopotentialRadialChannelVerifier__init__rejects_short_digest(
        self,
    ) -> None:
        """Reject the first eight hex digits even when they match the S1 digest."""
        with pytest.raises(
            expected_exception=ValueError, match="lowercase SHA-256 digest"
        ):
            SiliconPseudopotentialRadialChannelVerifier(sha256="ae3aefd0")
