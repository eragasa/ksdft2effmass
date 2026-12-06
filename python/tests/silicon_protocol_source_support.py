"""Resolve the exact historical inputs cited by the silicon reader."""

from pathlib import Path
from subprocess import check_output

# Both source inventories were introduced at this revision. They bind the
# inspected bytes, rather than constraining later versions of the same paths.
_READER_REVISION = "e5a7806c8c31d4b1287c1197a8305da04ce9bbd9"


def silicon_reader_source_bytes(repository_root: Path, relative: str) -> bytes:
    """Read the source bytes at the bound revision without switching the checkout."""
    path = Path(relative)
    assert not path.is_absolute() and ".." not in path.parts
    return check_output(
        ["git", "show", f"{_READER_REVISION}:{relative}"],
        cwd=repository_root,
    )
