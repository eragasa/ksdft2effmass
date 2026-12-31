"""Software verification of the historical Si radial-channel verifier.

Synthetic XML checks identity and metadata handling offline. These tests
neither read native calculation files nor validate a silicon basis.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from xml.etree import ElementTree

import pytest
from common_space.diagnostics.pseudopotential_radial_channels import (
    SiliconPseudopotentialRadialChannelVerifier,
)
from common_space.native_storage import SiliconNativeStorageMigration

pytestmark: list[pytest.MarkDecorator] = [
    pytest.mark.integration,
    pytest.mark.software_verification,
]


_SYNTHETIC_UPF: bytes = (
    b'<UPF version="2.0.1"><PP_NONLOCAL><PP_BETA.1 label="3S"/>'
    b'<PP_BETA.2 label="3S"/></PP_NONLOCAL><PP_PSWFC>'
    b'<PP_CHI.1 label="3S" l="0"/><PP_CHI.2 label="3P" l="1"/>'
    b"</PP_PSWFC></UPF>"
)


class TestSiliconPseudopotentialRadialChannelVerifier:
    """Exercise the verifier with distinct S1, C6 and C12 scratch locations."""

    def _synthetic_pseudopotential_occurrences(
        self, *, root: Path, payload: bytes = _SYNTHETIC_UPF
    ) -> tuple[
        SiliconNativeStorageMigration,
        SiliconPseudopotentialRadialChannelVerifier,
        tuple[Path, ...],
    ]:
        """Write three identical files for one verification scenario.

        Parameters
        ----------
        root : Path
            Framework-owned scratch directory, independent of native storage.
        payload : bytes
            Bind the verifier to these exact bytes so that XML or radial
            inventory checks can fail independently of authentication.

        Returns
        -------
        tuple
            Synthetic migration, verifier bound to the original fixture bytes
            and current UPF paths in S1, C6, C12 order.
        """
        occurrence_names: tuple[str, ...] = (
            "si-accepted-s1-parent-scf-gamma-k10-c42-20261031T070321Z",
            "si-accepted-s1-wannier-nscf-6x6x6-b20-david-c6-b20-v1",
            "si-accepted-s1-wannier-nscf-12x12x12-b20-david-c12-b20-v1",
        )
        storage: SiliconNativeStorageMigration = SiliconNativeStorageMigration(
            historical_root=root / "old",
            canonical_root=root / "current",
            occurrence_names=occurrence_names,
        )
        upf_paths: tuple[Path, ...] = tuple(
            storage.canonical_root / name / "run/Si.pbe-n-rrkjus_psl.1.0.0.UPF"
            for name in occurrence_names
        )
        for path in upf_paths:
            path.parent.mkdir(parents=True)
            path.write_bytes(data=payload)
        inventory_verifier: SiliconPseudopotentialRadialChannelVerifier = (
            SiliconPseudopotentialRadialChannelVerifier(
                byte_size=len(payload), sha256=hashlib.sha256(data=payload).hexdigest()
            )
        )
        return storage, inventory_verifier, upf_paths

    def test__SiliconPseudopotentialRadialChannelVerifier__execute__ignores_projectors(
        self, *, tmp_path: Path
    ) -> None:
        """Require the two ordered radial labels despite repeated s projectors.

        Parameters
        ----------
        tmp_path : Path
            Isolated files with distinct PP_NONLOCAL and PP_PSWFC sections.
        """
        storage, inventory_verifier, _ = self._synthetic_pseudopotential_occurrences(
            root=tmp_path
        )
        assert inventory_verifier.execute(storage=storage) == (("3S", "0"), ("3P", "1"))

    def test__SiliconPseudopotentialRadialChannelVerifier__execute__rejects_extra_s(
        self, *, tmp_path: Path
    ) -> None:
        """Reject a third radial child even when all three digests match.

        Parameters
        ----------
        tmp_path : Path
            Scratch locations for three authenticated but incompatible files.
        """
        storage, inventory_verifier, _ = self._synthetic_pseudopotential_occurrences(
            root=tmp_path,
            payload=_SYNTHETIC_UPF.replace(
                b"</PP_PSWFC>", b'<PP_CHI.3 label="4S" l="0"/></PP_PSWFC>'
            ),
        )
        with pytest.raises(
            expected_exception=ValueError, match="unexpected PP_PSWFC radial inventory"
        ):
            inventory_verifier.execute(storage=storage)

    @pytest.mark.parametrize(
        argnames="payload",
        argvalues=[
            pytest.param(_SYNTHETIC_UPF.replace(b"UPF", b"OTHER"), id="wrong-root"),
            pytest.param(
                _SYNTHETIC_UPF.replace(b"2.0.1", b"2.0.2"), id="unsupported-version"
            ),
            pytest.param(
                _SYNTHETIC_UPF.replace(b"PP_PSWFC", b"PP_OTHER"), id="missing-section"
            ),
            pytest.param(
                _SYNTHETIC_UPF.replace(b"</UPF>", b"<PP_PSWFC/></UPF>"),
                id="duplicate-section",
            ),
        ],
    )
    def test__SiliconPseudopotentialRadialChannelVerifier__execute__requires_upf_layout(
        self, *, tmp_path: Path, payload: bytes
    ) -> None:
        """Require one radial section directly under a UPF 2.0.1 root.

        Parameters
        ----------
        tmp_path : Path
            Isolated S1, C6 and C12 locations with matching digests.
        payload : bytes
            Well-formed XML retaining the correct radial labels but violating
            one structural requirement. Finding the labels alone must not pass.
        """
        storage, inventory_verifier, _ = self._synthetic_pseudopotential_occurrences(
            root=tmp_path, payload=payload
        )
        with pytest.raises(
            expected_exception=ValueError,
            match=r"expected one UPF 2\.0\.1 PP_PSWFC section",
        ):
            inventory_verifier.execute(storage=storage)

    def test__SiliconPseudopotentialRadialChannelVerifier__execute__rejects_broken_xml(
        self, *, tmp_path: Path
    ) -> None:
        """Distinguish an XML parse failure from a size or digest mismatch.

        Parameters
        ----------
        tmp_path : Path
            Three identical files with a complete radial section but no closing
            root tag. The expected identity covers the incomplete document.
        """
        storage, inventory_verifier, _ = self._synthetic_pseudopotential_occurrences(
            root=tmp_path, payload=_SYNTHETIC_UPF.removesuffix(b"</UPF>")
        )
        with pytest.raises(expected_exception=ElementTree.ParseError):
            inventory_verifier.execute(storage=storage)

    @pytest.mark.parametrize(
        argnames="occurrence_index",
        argvalues=[
            pytest.param(0, id="parent-scf"),
            pytest.param(1, id="c6-nscf"),
            pytest.param(2, id="c12-nscf"),
        ],
    )
    def test__SiliconPseudopotentialRadialChannelVerifier__execute__checks_digest_first(
        self, *, tmp_path: Path, occurrence_index: int
    ) -> None:
        """Require a digest failure, not an XML error, for one broken delimiter.

        Parameters
        ----------
        tmp_path : Path
            Scratch tree containing the three synthetic files.
        occurrence_index : int
            Which occurrence to corrupt without changing its length.
        """
        storage, inventory_verifier, upf_paths = (
            self._synthetic_pseudopotential_occurrences(root=tmp_path)
        )
        changed_path: Path = upf_paths[occurrence_index]
        changed_path.write_bytes(data=b"!" + changed_path.read_bytes()[1:])
        with pytest.raises(expected_exception=ValueError, match="UPF identity differs"):
            inventory_verifier.execute(storage=storage)

    def test__SiliconPseudopotentialRadialChannelVerifier__execute__rejects_substitutes(
        self, *, tmp_path: Path
    ) -> None:
        """Require the bound digest even when all radial records still agree.

        Parameters
        ----------
        tmp_path : Path
            Scratch files in which only the first projector label is changed.
        """
        storage, inventory_verifier, upf_paths = (
            self._synthetic_pseudopotential_occurrences(root=tmp_path)
        )
        for path in upf_paths:
            path.write_bytes(data=path.read_bytes().replace(b"3S", b"4S", 1))
        with pytest.raises(expected_exception=ValueError, match="UPF identity differs"):
            inventory_verifier.execute(storage=storage)

    def test__SiliconPseudopotentialRadialChannelVerifier__execute__rejects_truncation(
        self, *, tmp_path: Path
    ) -> None:
        """Require a size mismatch when one file is empty.

        Parameters
        ----------
        tmp_path : Path
            Scratch tree in which only the C6 file is truncated.
        """
        storage, inventory_verifier, upf_paths = (
            self._synthetic_pseudopotential_occurrences(root=tmp_path)
        )
        upf_paths[1].write_bytes(data=b"")
        with pytest.raises(
            expected_exception=ValueError, match="UPF byte count differs"
        ):
            inventory_verifier.execute(storage=storage)

    def test__SiliconPseudopotentialRadialChannelVerifier__execute__no_legacy_fallback(
        self, *, tmp_path: Path
    ) -> None:
        """Report a missing file despite an exact copy at the former location.

        Parameters
        ----------
        tmp_path : Path
            Isolated historical and current locations for the C12 file.
        """
        storage, inventory_verifier, upf_paths = (
            self._synthetic_pseudopotential_occurrences(root=tmp_path)
        )
        historical_path: Path = storage.historical_root / upf_paths[2].relative_to(
            storage.canonical_root
        )
        historical_path.parent.mkdir(parents=True)
        upf_paths[2].rename(target=historical_path)
        with pytest.raises(
            expected_exception=FileNotFoundError, match="unavailable regular UPF"
        ):
            inventory_verifier.execute(storage=storage)
