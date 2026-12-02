"""Explicit storage relocation for historical silicon source identities, not aliases."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path

type JsonValue = (
    None | bool | int | float | str | list[JsonValue] | dict[str, JsonValue]
)

_POLICY = (
    Path(__file__).resolve().parents[1]
    / "protocol/path-migrations/native-storage-001/migration.json"
)
_POLICY_SHA256 = "1b9b55d1534f5ff8ec6fbdc0d40cd0c6af4cbf4352403d764d6637d45b77903f"


@dataclass(frozen=True, slots=True, kw_only=True)
class SiliconNativeStorageMigration:
    """Separate recorded source identifiers from their one current storage root.

    Paths are absolute pathlib values and occurrence names are immutable strings.
    No filesystem discovery, existence-based fallback, compatibility symlink,
    scientific-source substitution or payload authentication is performed here.
    Existing readers must still authenticate every expected payload size/digest.
    Unrelated paths and explicitly excluded shared roots remain unchanged.
    """

    historical_root: Path
    canonical_root: Path
    occurrence_names: tuple[str, ...]
    excluded_roots: tuple[Path, ...] = ()

    def __post_init__(self) -> None:
        roots = (self.historical_root, self.canonical_root)
        if any(not isinstance(root, Path) or not root.is_absolute() for root in roots):
            raise TypeError("storage roots must be absolute pathlib paths")
        if any(".." in root.parts for root in roots) or roots[0] == roots[1]:
            raise ValueError("storage roots must be distinct and contain no traversal")
        if type(self.occurrence_names) is not tuple or not self.occurrence_names:
            raise TypeError("occurrence names must be a nonempty immutable tuple")
        for name in self.occurrence_names:
            if (
                type(name) is not str
                or not name
                or name in (".", "..")
                or "/" in name
                or "\\" in name
            ):
                raise ValueError("occurrence names must be single path components")
        if len(set(self.occurrence_names)) != len(self.occurrence_names):
            raise ValueError("occurrence names must be unique")
        if type(self.excluded_roots) is not tuple or any(
            not isinstance(root, Path) or not root.is_absolute() or ".." in root.parts
            for root in self.excluded_roots
        ):
            raise TypeError("excluded roots must be immutable absolute pathlib paths")

    def locate(self, recorded: Path) -> Path:
        """Resolve only the declared migration, without probing the former location."""
        if not isinstance(recorded, Path) or not recorded.is_absolute():
            raise TypeError("recorded source must be an absolute pathlib path")
        if ".." in recorded.parts:
            raise ValueError("recorded source must contain no path traversal")
        if any(recorded.is_relative_to(root) for root in self.excluded_roots):
            return recorded
        for root in (self.canonical_root, self.historical_root):
            if recorded.is_relative_to(root):
                relative = recorded.relative_to(root)
                if not relative.parts or relative.parts[0] not in self.occurrence_names:
                    raise ValueError(
                        "source occurrence is not in the migration contract"
                    )
                return self.canonical_root / relative
        return recorded

    @classmethod
    def retained(cls) -> SiliconNativeStorageMigration:
        """Consume the fixed migration policy before locating a source."""
        if _POLICY.is_symlink() or not _POLICY.is_file():
            raise ValueError("native storage migration policy must be a regular file")
        payload = _POLICY.read_bytes()
        if hashlib.sha256(payload).hexdigest() != _POLICY_SHA256:
            raise ValueError("native storage migration policy identity differs")
        return SiliconNativeStorageMigrationJson.decode(payload)


class SiliconNativeStorageMigrationJson:
    """Wire decoding for the fixed migration record; no discovery or authority inference."""

    @staticmethod
    def _text(value: JsonValue) -> str:
        if type(value) is not str or not value:
            raise ValueError("migration path must be a nonempty string")
        return value

    @classmethod
    def decode(cls, payload: bytes) -> SiliconNativeStorageMigration:
        if type(payload) is not bytes:
            raise TypeError("migration record must be immutable bytes")
        value: JsonValue = json.loads(payload)
        if not isinstance(value, dict):
            raise ValueError("migration record must be an object")
        if value.get("schema") != "silicon-native-storage-path-migration-v1":
            raise ValueError("unsupported native storage migration schema")
        historical = Path(cls._text(value["historical_root"]))
        canonical = Path(cls._text(value["canonical_root"]))
        rows = value["occurrences"]
        exclusions = value["excluded"]
        if not isinstance(rows, list) or not isinstance(exclusions, list):
            raise ValueError("migration occurrences/exclusions must be lists")
        names: list[str] = []
        for row in rows:
            if not isinstance(row, dict):
                raise ValueError("migration occurrence must be an object")
            old = Path(cls._text(row["old_root"]))
            new = Path(cls._text(row["new_root"]))
            if old.parent != historical or new != canonical / old.name:
                raise ValueError("migration must preserve the exact occurrence name")
            names.append(old.name)
        return SiliconNativeStorageMigration(
            historical_root=historical,
            canonical_root=canonical,
            occurrence_names=tuple(names),
            excluded_roots=tuple(Path(cls._text(item)) for item in exclusions),
        )
