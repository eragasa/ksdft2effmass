"""Software verification of QuantityOfInterestResultValueSerializer.

Evidence profile: claim_bearing

Scope: sanitize operational and representation-limit failures.
"""

import hashlib
from typing import Never

import pytest

from ksdft2effmass.analysis import (
    QuantityOfInterestResultValueSerializer,
)
from ksdft2effmass.workflows import (
    WorkflowPersistenceFailureCode,
)

from .resources.qoi_wire_cases import (
    fixture_bytes,
    make_envelope,
    make_value,
)

pytestmark = [pytest.mark.integration, pytest.mark.software_verification]
SUT = QuantityOfInterestResultValueSerializer


class TestQuantityOfInterestResultValueSerializer:
    """Own this QuantityOfInterestResultValueSerializer requirement."""

    @staticmethod
    def raise_digest_error(payload: bytes) -> Never:
        raise RuntimeError("synthetic exception text must not escape")

    @staticmethod
    def raise_digest_limit(payload: bytes) -> Never:
        raise MemoryError("synthetic allocation limit must not escape")

    @pytest.mark.parametrize(
        "phase,limit,code",
        [
            pytest.param(
                "encode",
                False,
                WorkflowPersistenceFailureCode.CODEC_ERROR,
                id="encoding_operational_error",
            ),
            pytest.param(
                "decode",
                False,
                WorkflowPersistenceFailureCode.CODEC_ERROR,
                id="decoding_operational_error",
            ),
            pytest.param(
                "encode",
                True,
                WorkflowPersistenceFailureCode.REPRESENTATION_LIMIT,
                id="encoding_allocation_limit",
            ),
            pytest.param(
                "decode",
                True,
                WorkflowPersistenceFailureCode.REPRESENTATION_LIMIT,
                id="decoding_allocation_limit",
            ),
        ],
    )
    def test__QuantityOfInterestResultValueSerializer__codec_sanitizes_failures(
        self,
        monkeypatch: pytest.MonkeyPatch,
        phase: str,
        limit: bool,
        code: WorkflowPersistenceFailureCode,
    ) -> None:
        """Evidence ID: SV-QOI-CODEC-012

        Requirement: Operational/representation errors are represented without payloads.

        Method: Replace the standard-library digest seam for one isolated operation.

        Oracle: Closed failure vocabulary and literal sanitized diagnostic contract.

        Acceptance: Error has the exact closed code and no value or exception text.

        Interpretation: Failed operations cannot return empty encoded/decoded success.

        Limitations: These are controlled local digest faults, not hardware failures.
        """
        envelope = make_envelope(fixture_bytes())
        value = make_value()
        monkeypatch.setattr(
            hashlib,
            "sha256",
            self.raise_digest_limit if limit else self.raise_digest_error,
        )
        codec = QuantityOfInterestResultValueSerializer()
        if phase == "encode":
            encoded = codec.encode(value)
            assert encoded.status == "error" and encoded.encoded is None
            failure = encoded.failure
        else:
            decoded = codec.decode(envelope)
            assert decoded.status == "error" and decoded.value is None
            failure = decoded.failure
        assert failure is not None and failure.code is code
        assert failure.phase == phase
        assert (
            failure.diagnostic == "scalar result codec did not produce a complete value"
        )
        assert "must not escape" not in repr(failure)
