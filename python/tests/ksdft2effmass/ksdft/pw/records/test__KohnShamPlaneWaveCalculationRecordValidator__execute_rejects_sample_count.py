r"""Software verification of ``KohnShamPlaneWaveCalculationRecordValidator``.

Evidence profile: routine

Bounded artifact scope: cross-object scale and sampled-point-count compatibility.

Facet and represented meaning

The ActionObject validates compatibility among independently valid periodic and
Kohn--Sham components of one aggregate plane-wave record.

Intrinsic and cross-object scope

Exact reciprocal/k-point scale and spectrum/k-point count agreement are covered;
intrinsic component invariants remain with their DataObjects.

VVUQ and scientific exclusions

Validation is software verification only and establishes no physical adequacy,
numerical verification, scientific validation, or uncertainty quantification.
"""

from __future__ import annotations

from dataclasses import replace

import pytest

from ksdft2effmass.ksdft.pw import KohnShamPlaneWaveCalculationRecordValidator

from .plane_wave_record_cases import make_record

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = KohnShamPlaneWaveCalculationRecordValidator


class TestKohnShamPlaneWaveCalculationRecordValidator:
    """Own the module's maintained collected test evidence."""

    def test__KohnShamPlaneWaveCalculationRecordValidator__execute_rejects_sample_count(
        self,
    ) -> None:
        """Evidence ID: SV-KSDFT-007

        Requirement: Spectrum-row and sampled-k-point count disagreement is rejected by
        the ActionObject rather than aggregate DataObject construction.

        Acceptance: The aggregate constructs and ``execute`` raises ``ValueError``.
        """
        record = make_record()
        spectrum = replace(
            record.spectrum,
            eigenvalues=((-0.5,), (-0.4,)),
            occupations=((1.0,), (1.0,)),
        )
        incompatible = replace(record, spectrum=spectrum)
        with pytest.raises(ValueError, match="counts must agree"):
            KohnShamPlaneWaveCalculationRecordValidator().execute(incompatible)
