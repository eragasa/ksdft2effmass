r"""Software verification of ``ApplicationResultValueSerializer``.

Bounded artifact scope: explicit immutable seven-family codec composition.

Evidence profile: claim_bearing

Facet and represented meaning

Seven fixed literal wires establish outward routing and complete nested agreement.

Intrinsic and cross-object scope

This codec binds three exact owners and routes concrete types without discovery.
Owning codecs retain complete field, precision and invariant evidence separately.

VVUQ and scientific exclusions

Software verification only; no composition root, aggregate repository, scientific
execution, numerical validation, authority or human acceptance is established.
"""

import pytest

from ksdft2effmass.application import ApplicationResultValueSerializer

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]


class TestApplicationPackageExports:
    """Own the exact package export inventory."""

    def test__init__exports(self) -> None:
        """Evidence ID: SV-APPLICATION-RESULT-CODEC-010

        Requirement: The new application package exposes only its minimal codec.

        Method: Inspect the supported public package inventory and concrete export.

        Oracle: Exactly ApplicationResultValueSerializer, not a root or registry.

        Acceptance: Exact export inventory and imported class agree.

        Interpretation: This chunk does not claim application composition completion.

        Limitations: No dependency-direction claim is inferred from export presence.
        """
        import ksdft2effmass.application as application

        assert application.__all__ == ["ApplicationResultValueSerializer"]
        assert (
            application.ApplicationResultValueSerializer
            is ApplicationResultValueSerializer
        )
