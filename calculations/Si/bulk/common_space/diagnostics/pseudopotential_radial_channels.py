"""Read-only check of the three historical Si files cited in Chapter 21.

Run as ``python -m common_space.diagnostics.pseudopotential_radial_channels`` from the
bulk owner. Inspect literal XML metadata only after authenticating the exact
payload. This is not a general UPF parser or a calculation admission procedure.
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from pathlib import Path
from xml.etree import ElementTree

from common_space.native_storage import SiliconNativeStorageMigration

# These names are the three distinct occurrence identities in native-storage-001.
_OCCURRENCES: tuple[str, ...] = (
    "si-accepted-s1-parent-scf-gamma-k10-c42-20261031T070321Z",
    "si-accepted-s1-wannier-nscf-6x6x6-b20-david-c6-b20-v1",
    "si-accepted-s1-wannier-nscf-12x12x12-b20-david-c12-b20-v1",
)
_FILE: str = "Si.pbe-n-rrkjus_psl.1.0.0.UPF"


@dataclass(frozen=True, slots=True, kw_only=True)
class SiliconPseudopotentialRadialChannelVerifier:
    """Verify S1, C6 and C12 against one immutable pseudopotential identity.

    Alternate identities are for synthetic fixtures only. The CLI always binds
    the historical S1 inventory and never substitutes another occurrence.

    Parameters
    ----------
    byte_size : int
        Positive built-in integer in bytes, without fixed-width conversion.
    sha256 : str
        Full lowercase hexadecimal digest of the expected file.

    Raises
    ------
    ValueError
        The supplied size or digest is invalid.
    """

    byte_size: int = 1_299_382
    sha256: str = "ae3aefd0811f9499dbc4a72f1f9ae02ef4fc7f3568bf6f559b68668719c69e2b"

    def __post_init__(self) -> None:
        """Validate both identity fields before any filesystem access."""
        if type(self.byte_size) is not int or self.byte_size <= 0:
            raise ValueError("expected a positive integer byte count")
        if (
            type(self.sha256) is not str
            or re.fullmatch(pattern="[0-9a-f]{64}", string=self.sha256) is None
        ):
            raise ValueError("expected a lowercase SHA-256 digest")

    def _read_verified_payload(self, *, path: Path) -> bytes:
        """Authenticate a single occurrence before comparing radial records.

        Parameters
        ----------
        path : Path
            Migrated absolute path to the expected UPF file.

        Returns
        -------
        bytes
            Unmodified contents matching the bound byte count and digest.

        Raises
        ------
        OSError
            The regular file is unavailable or the path contains a link.
        ValueError
            The byte count or digest differs from the bound identity.
        """
        if path.resolve() != path or not path.is_file():
            raise FileNotFoundError(f"unavailable regular UPF: {path}")
        if path.stat().st_size != self.byte_size:
            raise ValueError(f"UPF byte count differs: {path}")
        payload: bytes = path.read_bytes()
        if (
            len(payload) != self.byte_size
            or hashlib.sha256(data=payload).hexdigest() != self.sha256
        ):
            raise ValueError(f"UPF identity differs: {path}")
        return payload

    def execute(
        self, *, storage: SiliconNativeStorageMigration
    ) -> tuple[tuple[str, str], ...]:
        """Verify all three files and inspect their shared radial records.

        Parameters
        ----------
        storage : SiliconNativeStorageMigration
            Occurrence mapping; never search for substitutes.

        Returns
        -------
        tuple of pairs of str
            Literal radial labels and angular momentum indices in file order.

        Raises
        ------
        OSError
            An expected file is unavailable.
        ValueError
            A file identity, occurrence binding or radial record differs.
        ElementTree.ParseError
            The verified bytes do not form a well-formed XML document.
        """
        payloads: tuple[bytes, ...] = tuple(
            self._read_verified_payload(
                path=storage.locate(
                    recorded=storage.historical_root / name / "run" / _FILE
                )
            )
            for name in _OCCURRENCES
        )
        if not payloads[0] == payloads[1] == payloads[2]:
            raise ValueError("S1, C6 and C12 UPFs differ")
        root: ElementTree.Element = ElementTree.fromstring(text=payloads[0])
        radial_sections: list[ElementTree.Element] = root.findall(path="PP_PSWFC")
        if (
            root.tag != "UPF"
            or root.get(key="version") != "2.0.1"
            or len(radial_sections) != 1
        ):
            raise ValueError("expected one UPF 2.0.1 PP_PSWFC section")
        # Check every direct child. Beta projectors in PP_NONLOCAL do not add
        # a radial trial, and an extra PP_CHI must not silently disappear.
        radial_records: tuple[tuple[str, str, str], ...] = tuple(
            (node.tag, node.get(key="label", default=""), node.get(key="l", default=""))
            for node in radial_sections[0]
        )
        if radial_records != (("PP_CHI.1", "3S", "0"), ("PP_CHI.2", "3P", "1")):
            raise ValueError("unexpected PP_PSWFC radial inventory")
        return tuple(
            (label, angular_momentum) for _, label, angular_momentum in radial_records
        )


if __name__ == "__main__":
    inventory_verifier: SiliconPseudopotentialRadialChannelVerifier = (
        SiliconPseudopotentialRadialChannelVerifier()
    )
    try:
        radial_channels: tuple[tuple[str, str], ...] = inventory_verifier.execute(
            storage=SiliconNativeStorageMigration.retained()
        )
    except OSError as error:
        raise SystemExit(f"Inventory unavailable: {error}") from error
    except (ValueError, ElementTree.ParseError) as error:
        raise SystemExit(f"Inventory rejected: {error}") from error
    print(
        f"S1 = C6 = C12: {inventory_verifier.byte_size} bytes, "
        f"SHA-256 {inventory_verifier.sha256}; PP_PSWFC {radial_channels}"
    )
