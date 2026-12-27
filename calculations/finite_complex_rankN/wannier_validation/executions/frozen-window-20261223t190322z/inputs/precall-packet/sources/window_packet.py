"""Bounded readers for the frozen-window experiment's sealed plan and artifacts."""

import json
from hashlib import sha256
from pathlib import Path
from typing import Literal, TypedDict, cast

CASE_NAMES = ("gapped", "tied_cutoff")


type RunKind = Literal["software-control", "numerical-capture"]
type _JSON = str | int | float | bool | None | list[_JSON] | dict[str, _JSON]


class Artifact(TypedDict):
    filename: str
    sha256: str


class Coordinates(TypedDict):
    ambient_basis: list[str]
    basis_metric: str
    index_origin: int
    window_columns: list[int]
    retained_rank: int
    neighbor_comparison_maps: dict[str, str]


class ProjectorEntries(TypedDict):
    entry_order: list[str]
    denominator: int
    unlisted_entries: str
    neighbor_u: list[list[int]]
    neighbor_v: list[list[int]]


class CaseInput(TypedDict):
    name: str
    weights: dict[str, str]


class CallerInputs(TypedDict):
    coordinates: Coordinates
    neighbor_projectors: ProjectorEntries
    cases: list[CaseInput]


class Runtime(TypedDict):
    machine: str
    byte_order: str
    macos: str
    macos_build: str
    backend_linkage_sha256: str
    python: str
    numpy: str
    python_executable_sha256: str
    eigh_extension_sha256: str
    array_extension_sha256: str
    environment: dict[str, str]


class Plan(TypedDict):
    schema: Literal[1]
    owner_commit: str
    case_order: list[str]
    caller_inputs: Artifact
    fixture_oracle: Artifact
    sources: dict[str, str]
    runtime: Runtime


class CaseCapture(TypedDict):
    name: str
    coefficient_file: str
    coefficient_sha256: str
    eigenvalues_hex: list[str]
    cutoff_gap_hex: str | None


class RuntimeObservation(TypedDict):
    macos_build: str
    backend_linkage_sha256: str


class CaptureContext(TypedDict):
    schema: Literal[2]
    kind: RunKind
    plan_sha256: str
    owner_commit: str
    caller_input_sha256: str
    runtime_checks: RuntimeObservation | None


class CaseReceipt(CaptureContext):
    case: CaseCapture


class RunCase(TypedDict):
    name: str
    status: Literal["captured", "failed", "not_attempted"]
    case_receipt_sha256: str | None
    error: str | None


class CaptureReceipt(CaptureContext):
    status: Literal["completed", "incomplete"]
    cases: list[RunCase]


def digest(data: bytes) -> str:
    return sha256(data).hexdigest()


def read_artifact(
    path: Path, expected_sha256: str, limit: int, *, exact_size: bool = False
) -> bytes:
    """Check length and bytes before parsing a plan, input or result."""
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"expected regular artifact: {path.name}")
    with path.open("rb") as source:
        data = source.read(limit + 1)
    if len(data) > limit or (exact_size and len(data) != limit):
        raise ValueError(f"unexpected artifact extent: {path.name}")
    if digest(data) != expected_sha256:
        raise ValueError(f"artifact digest mismatch: {path.name}")
    return data


def _members(pairs: list[tuple[str, _JSON]]) -> dict[str, _JSON]:
    values = dict(pairs)
    if len(values) != len(pairs):
        raise ValueError("duplicate JSON artifact member")
    return values


def read_plan(packet: Path, plan_sha256: str) -> Plan:
    body = read_artifact(packet / "plan.json", plan_sha256, 16_384)
    plan = cast(Plan, json.loads(body, object_pairs_hook=_members))
    if (
        plan["schema"] != 1
        or tuple(plan["case_order"]) != CASE_NAMES
        or plan["caller_inputs"]["filename"] != "inputs/cases.json"
        or plan["fixture_oracle"]["filename"] != "oracle/fixture.json"
    ):
        raise ValueError("unsupported Stage 2 capture plan")
    return plan


def read_inputs(packet: Path, plan: Plan) -> CallerInputs:
    entry = plan["caller_inputs"]
    body = read_artifact(packet / entry["filename"], entry["sha256"], 8192)
    return cast(CallerInputs, json.loads(body, object_pairs_hook=_members))


def read_receipt(run: Path, receipt_sha256: str) -> CaptureReceipt:
    body = read_artifact(run / "capture.json", receipt_sha256, 4096)
    receipt = cast(CaptureReceipt, json.loads(body, object_pairs_hook=_members))
    if set(receipt) != set(CaptureReceipt.__annotations__) or receipt["schema"] != 2:
        raise ValueError("unsupported Stage 2 capture summary")
    if any(set(case) != set(RunCase.__annotations__) for case in receipt["cases"]):
        raise ValueError("unsupported Stage 2 case status")
    return receipt


def read_case_receipt(run: Path, name: str, receipt_sha256: str) -> CaseReceipt:
    if name not in CASE_NAMES:
        raise ValueError("unrecognized Stage 2 case")
    body = read_artifact(run / f"{name}.case.json", receipt_sha256, 2048)
    receipt = cast(CaseReceipt, json.loads(body, object_pairs_hook=_members))
    if set(receipt) != set(CaseReceipt.__annotations__) or receipt["schema"] != 2:
        raise ValueError("unsupported Stage 2 case receipt")
    if (
        set(receipt["case"]) != set(CaseCapture.__annotations__)
        or receipt["case"]["name"] != name
    ):
        raise ValueError("case receipt does not match the requested case")
    return receipt
