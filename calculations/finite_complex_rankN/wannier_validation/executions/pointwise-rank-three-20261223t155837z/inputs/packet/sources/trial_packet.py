"""Version-bound plans and receipts for the two-case synthetic capture."""

import json
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
from typing import Literal, TypedDict, cast


class RuntimePin(TypedDict):
    machine: str
    macos: str
    python: str
    python_executable_sha256: str
    numpy: str
    lapack_extension_sha256: str
    multiarray_extension_sha256: str
    binary_linkage_report_sha256: str
    byte_order: str
    required_future_environment: dict[str, str]


class Plan(TypedDict):
    schema_version: Literal[1]
    owner_commit: str
    formal_commit: str
    sources: dict[str, str]
    inputs: dict[str, str]
    oracle: dict[str, str]
    controls: dict[str, str]
    candidate_runtime: RuntimePin
    rank_floor: float
    squared_budget_exponent: Literal[80]
    case_order: list[str]


type CaptureKind = Literal["software-control", "numerical-capture"]


class CaptureReceipt(TypedDict):
    schema_version: Literal[1]
    kind: CaptureKind
    plan_sha256: str
    owner_commit: str
    full_rank_outcome: Literal["success"]
    full_rank_minimum_hex: str
    actual_frame_sha256: str
    rank_loss_outcome: Literal["projected_rank_loss"]
    rank_loss_minimum_hex: str


def digest(data: bytes) -> str:
    return sha256(data).hexdigest()


@dataclass(frozen=True, slots=True)
class TrialArtifact:
    """Read a bounded regular file only at its specified SHA-256 identity."""

    path: Path
    sha256: str

    def read(self, limit: int, /, *, exact_size: bool = False) -> bytes:
        if self.path.is_symlink() or not self.path.is_file():
            raise ValueError(f"expected regular artifact: {self.path.name}")
        with self.path.open("rb") as source:
            body = source.read(limit + 1)
        if len(body) > limit or (exact_size and len(body) != limit):
            raise ValueError(f"unexpected artifact extent: {self.path.name}")
        if digest(body) != self.sha256:
            raise ValueError(f"artifact digest mismatch: {self.path.name}")
        return body


type _Json = str | int | float | bool | None | list[_Json] | dict[str, _Json]


def _object_members(pairs: list[tuple[str, _Json]]) -> dict[str, _Json]:
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate receipt or plan member")
    return result


def read_plan(packet: Path, sha256: str) -> Plan:
    data = TrialArtifact(packet / "plan.json", sha256).read(16_384)
    # Inspect the sealed plan before relying on version-specific properties.
    plan = cast(Plan, json.loads(data, object_pairs_hook=_object_members))
    if (
        plan["schema_version"] != 1
        or plan["rank_floor"] != 0.5
        or plan["squared_budget_exponent"] != 80
        or plan["case_order"] != ["full-rank", "rank-loss"]
        or set(plan["inputs"])
        != {"outer.bin", "trials-full-rank.bin", "trials-rank-loss.bin"}
    ):
        raise ValueError("unsupported rank-three caller plan")
    return plan


def read_receipt(run: Path, sha256: str) -> CaptureReceipt:
    data = TrialArtifact(run / "capture.json", sha256).read(2048)
    receipt = cast(CaptureReceipt, json.loads(data, object_pairs_hook=_object_members))
    if (
        set(receipt) != set(CaptureReceipt.__annotations__)
        or receipt["schema_version"] != 1
    ):
        raise ValueError("unsupported capture receipt")
    return receipt
