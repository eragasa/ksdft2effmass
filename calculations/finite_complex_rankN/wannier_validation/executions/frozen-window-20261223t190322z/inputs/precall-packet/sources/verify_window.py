"""Independently check sealed Stage 2 coefficient bytes with exact arithmetic."""

from __future__ import annotations

import json
from argparse import ArgumentParser
from dataclasses import dataclass
from fractions import Fraction
from math import isfinite
from pathlib import Path
from struct import iter_unpack
from typing import Literal, TypedDict, cast

from window_packet import (
    CASE_NAMES,
    CaptureContext,
    CaseInput,
    Coordinates,
    Plan,
    ProjectorEntries,
    RunKind,
    read_artifact,
    read_case_receipt,
    read_inputs,
    read_plan,
    read_receipt,
)


class OracleCase(CaseInput):
    maximum_trace_score: str
    cutoff_gap: str
    unique_ambient_maximizing_projector: str | None


class Acceptance(TypedDict):
    coefficient_frame_shape: list[int]
    gram_defect_frobenius_max: str
    trace_score_absolute_error_max: str
    gapped_projector_frobenius_error_max: str
    tied_cutoff_reference_projector_comparison: bool


class Oracle(TypedDict):
    coordinates: Coordinates
    neighbor_projectors: ProjectorEntries
    cases: list[OracleCase]
    proposed_numerical_acceptance: Acceptance


class CaseCheck(TypedDict):
    name: str
    coefficient_sha256: str
    exact_fixture_cutoff_gap: str
    backend_cutoff_gap_estimate_hex: str | None
    gram_defect_squared: str
    trace_score: str
    trace_score_absolute_error: str
    frame_product_deviation_squared: str | None
    gram_pass: bool
    score_pass: bool
    reference_projector_check: Literal["passed", "failed", "not_applicable"]
    meets_fixture_tolerances: bool


@dataclass(frozen=True, slots=True)
class _RationalComplex:
    real: Fraction = Fraction(0)
    imag: Fraction = Fraction(0)

    def conjugate(self) -> _RationalComplex:
        return _RationalComplex(self.real, -self.imag)

    def __add__(self, other: _RationalComplex) -> _RationalComplex:
        return _RationalComplex(self.real + other.real, self.imag + other.imag)

    def __sub__(self, other: _RationalComplex) -> _RationalComplex:
        return _RationalComplex(self.real - other.real, self.imag - other.imag)

    def __mul__(self, other: _RationalComplex) -> _RationalComplex:
        return _RationalComplex(
            self.real * other.real - self.imag * other.imag,
            self.real * other.imag + self.imag * other.real,
        )

    def norm_squared(self) -> Fraction:
        return self.real**2 + self.imag**2


_ZERO = _RationalComplex()
type _Rows = tuple[tuple[_RationalComplex, ...], ...]


def _adjoint(matrix: _Rows) -> _Rows:
    return tuple(
        tuple(value.conjugate() for value in col) for col in zip(*matrix, strict=True)
    )


def _multiply(left: _Rows, right: _Rows) -> _Rows:
    cols = tuple(zip(*right, strict=True))
    return tuple(
        tuple(
            sum((a * b for a, b in zip(row, col, strict=True)), _ZERO) for col in cols
        )
        for row in left
    )


def _frobenius_difference_squared(left: _Rows, right: _Rows) -> Fraction:
    return sum(
        (
            (a - b).norm_squared()
            for row, ref in zip(left, right, strict=True)
            for a, b in zip(row, ref, strict=True)
        ),
        Fraction(0),
    )


def _decode(payload: bytes) -> _Rows:
    pairs = tuple(iter_unpack("<dd", payload))
    if len(pairs) != 12 or any(
        not (isfinite(real) and isfinite(imag)) for real, imag in pairs
    ):
        raise ValueError("coefficient words must be a finite 4x3 frame")
    complex_pairs = tuple(
        _RationalComplex(Fraction.from_float(real), Fraction.from_float(imag))
        for real, imag in pairs
    )
    return tuple(complex_pairs[start : start + 3] for start in range(0, 12, 3))


def _ambient(entries: list[list[int]], denominator: int) -> _Rows:
    values: dict[tuple[int, int], _RationalComplex] = {}
    for i, j, real, imag in entries:
        if (i, j) in values or not (0 <= i < 5 and 0 <= j < 5):
            raise ValueError("invalid oracle projector index")
        values[i, j] = _RationalComplex(
            Fraction(real, denominator), Fraction(imag, denominator)
        )
    return tuple(tuple(values.get((i, j), _ZERO) for j in range(5)) for i in range(5))


def _check_case(
    oracle: Oracle,
    case: OracleCase,
    frame: _Rows,
    frame_sha256: str,
    backend_cutoff_gap_estimate_hex: str | None,
) -> CaseCheck:
    specs = oracle["neighbor_projectors"]
    u = _ambient(specs["neighbor_u"], specs["denominator"])
    v = _ambient(specs["neighbor_v"], specs["denominator"])
    weight_u = _RationalComplex(Fraction(case["weights"]["neighbor_u"]))
    weight_v = _RationalComplex(Fraction(case["weights"]["neighbor_v"]))
    cols = oracle["coordinates"]["window_columns"]
    # B consists of ambient coordinate vectors, so B†KB is precisely this submatrix.
    score_matrix = tuple(
        tuple(weight_u * u[i][j] + weight_v * v[i][j] for j in cols) for i in cols
    )
    frame_h = _adjoint(frame)
    gram = _multiply(frame_h, frame)
    identity = tuple(
        tuple(_RationalComplex(Fraction(i == j)) for j in range(3)) for i in range(3)
    )
    gram_defect_sq = _frobenius_difference_squared(gram, identity)
    score_representation = _multiply(_multiply(frame_h, score_matrix), frame)
    trace = sum((score_representation[i][i] for i in range(3)), _ZERO)
    if trace.imag != 0:
        raise ValueError("oracle score is not real")
    score_error = abs(trace.real - Fraction(case["maximum_trace_score"]))
    acceptance = oracle["proposed_numerical_acceptance"]
    gram_ok = gram_defect_sq <= Fraction(acceptance["gram_defect_frobenius_max"]) ** 2
    score_ok = score_error <= Fraction(acceptance["trace_score_absolute_error_max"])
    fixture_gap = Fraction(case["cutoff_gap"])
    frame_product_deviation_sq = None
    reference_check: Literal["passed", "failed", "not_applicable"] = "not_applicable"
    if case["name"] == "gapped":
        if (
            case["unique_ambient_maximizing_projector"] != "neighbor_u"
            or fixture_gap <= 0
        ):
            raise ValueError("missing gapped projector oracle")
        reference = tuple(tuple(u[i][j] for j in cols) for i in cols)
        # A tolerance on the Gram defect does not make C C† idempotent.
        frame_product_deviation_sq = _frobenius_difference_squared(
            _multiply(frame, frame_h), reference
        )
        reference_check = (
            "passed"
            if frame_product_deviation_sq
            <= Fraction(acceptance["gapped_projector_frobenius_error_max"]) ** 2
            else "failed"
        )
    elif case["unique_ambient_maximizing_projector"] is not None or fixture_gap != 0:
        raise ValueError("tied fixture must not prescribe one reference projector")
    return {
        "name": case["name"],
        "coefficient_sha256": frame_sha256,
        "exact_fixture_cutoff_gap": str(fixture_gap),
        "backend_cutoff_gap_estimate_hex": backend_cutoff_gap_estimate_hex,
        "gram_defect_squared": str(gram_defect_sq),
        "trace_score": str(trace.real),
        "trace_score_absolute_error": str(score_error),
        "frame_product_deviation_squared": str(frame_product_deviation_sq)
        if frame_product_deviation_sq is not None
        else None,
        "gram_pass": gram_ok,
        "score_pass": score_ok,
        "reference_projector_check": reference_check,
        "meets_fixture_tolerances": gram_ok
        and score_ok
        and reference_check != "failed",
    }


def _verification_inputs(packet: Path, plan_sha256: str) -> tuple[Plan, Oracle]:
    plan = read_plan(packet, plan_sha256)
    for name in ("window_packet.py", "verify_window.py"):
        read_artifact(packet / "sources" / name, plan["sources"][name], 16_384)
    inputs = read_inputs(packet, plan)
    entry = plan["fixture_oracle"]
    oracle = cast(
        Oracle,
        json.loads(read_artifact(packet / entry["filename"], entry["sha256"], 16_384)),
    )
    if (
        oracle["coordinates"] != inputs["coordinates"]
        or oracle["neighbor_projectors"] != inputs["neighbor_projectors"]
        or [
            {"name": case["name"], "weights": case["weights"]}
            for case in oracle["cases"]
        ]
        != inputs["cases"]
        or oracle["coordinates"]["window_columns"] != [0, 1, 2, 3]
        or oracle["proposed_numerical_acceptance"]["coefficient_frame_shape"] != [4, 3]
        or oracle["proposed_numerical_acceptance"][
            "tied_cutoff_reference_projector_comparison"
        ]
    ):
        raise ValueError(
            "caller inputs or comparison policy do not match the fixture oracle"
        )
    if tuple(case["name"] for case in oracle["cases"]) != CASE_NAMES:
        raise ValueError("unexpected oracle case order")
    return plan, oracle


def _check_context(
    receipt: CaptureContext, plan: Plan, plan_sha256: str, kind: RunKind, run: Path
) -> None:
    if (
        receipt["kind"] != kind
        or receipt["plan_sha256"] != plan_sha256
        or receipt["owner_commit"] != plan["owner_commit"]
        or receipt["caller_input_sha256"] != plan["caller_inputs"]["sha256"]
    ):
        raise ValueError("capture receipt does not match the plan or run kind")
    runtime = receipt["runtime_checks"]
    if kind == "numerical-capture":
        if runtime != {
            "macos_build": plan["runtime"]["macos_build"],
            "backend_linkage_sha256": plan["runtime"]["backend_linkage_sha256"],
        }:
            raise ValueError("missing or mismatched capture runtime checks")
        read_artifact(
            run / "backend-linkage.txt", plan["runtime"]["backend_linkage_sha256"], 8192
        )
    elif runtime is not None:
        raise ValueError("software controls must not claim capture runtime checks")


def _verify_case(
    plan: Plan,
    oracle: Oracle,
    plan_sha256: str,
    run: Path,
    name: str,
    receipt_sha256: str,
    kind: RunKind,
) -> CaseCheck:
    receipt = read_case_receipt(run, name, receipt_sha256)
    _check_context(receipt, plan, plan_sha256, kind, run)
    expected = oracle["cases"][CASE_NAMES.index(name)]
    case = receipt["case"]
    filename = f"{name}.coefficients.bin"
    if case["coefficient_file"] != filename:
        raise ValueError("unrecognized coefficient payload path")
    sha256 = case["coefficient_sha256"]
    payload = read_artifact(run / filename, sha256, 192, exact_size=True)
    return _check_case(
        oracle, expected, _decode(payload), sha256, case["cutoff_gap_hex"]
    )


def verify_case(
    packet: Path,
    plan_sha256: str,
    run: Path,
    name: str,
    receipt_sha256: str,
    kind: RunKind,
) -> CaseCheck:
    """Verify one completed case even when the run did not complete as a pair."""
    plan, oracle = _verification_inputs(packet, plan_sha256)
    return _verify_case(plan, oracle, plan_sha256, run, name, receipt_sha256, kind)


def verify(
    packet: Path, plan_sha256: str, run: Path, receipt_sha256: str, kind: RunKind
) -> tuple[CaseCheck, ...]:
    """Verify a completed pair without importing the producer or a backend."""
    plan, oracle = _verification_inputs(packet, plan_sha256)
    receipt = read_receipt(run, receipt_sha256)
    _check_context(receipt, plan, plan_sha256, kind, run)
    if tuple(case["name"] for case in receipt["cases"]) != CASE_NAMES:
        raise ValueError("unexpected capture summary case order")
    if receipt["status"] != "completed":
        raise ValueError(
            "incomplete capture cannot verify as a pair; use a completed case receipt"
        )
    records = []
    for case in receipt["cases"]:
        case_sha256 = case["case_receipt_sha256"]
        if (
            case["status"] != "captured"
            or case_sha256 is None
            or case["error"] is not None
        ):
            raise ValueError("completed capture summary must bind both case receipts")
        records.append(
            _verify_case(
                plan, oracle, plan_sha256, run, case["name"], case_sha256, kind
            )
        )
    return tuple(records)


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--plan-sha256", required=True)
    parser.add_argument(
        "--receipt-sha256",
        required=True,
        help="digest of capture.json, or of the selected case receipt with --case",
    )
    parser.add_argument(
        "--case", choices=CASE_NAMES, help="verify only one completed case"
    )
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    packet = Path(__file__).resolve().parents[1]
    if args.output.resolve().is_relative_to(packet):
        parser.error("verification output must be outside the sealed packet")
    if args.case is None:
        records = verify(
            packet,
            args.plan_sha256,
            args.run_dir,
            args.receipt_sha256,
            "numerical-capture",
        )
        scope = "two_cases"
    else:
        records = (
            verify_case(
                packet,
                args.plan_sha256,
                args.run_dir,
                args.case,
                args.receipt_sha256,
                "numerical-capture",
            ),
        )
        scope = "single_case"
    meets_tolerances = all(record["meets_fixture_tolerances"] for record in records)
    subject = (
        "The captured frame"
        if scope == "single_case"
        else "Both captured frames"
        if meets_tolerances
        else "At least one captured frame"
    )
    verb = "met" if meets_tolerances else "did not meet"
    with args.output.open("x", encoding="utf-8") as output:
        json.dump(
            {
                "schema": 3,
                "scope": scope,
                "plan_sha256": args.plan_sha256,
                "receipt_sha256": args.receipt_sha256,
                "method": "exact rational arithmetic on decoded binary64 words",
                "all_frames_meet_fixture_tolerances": meets_tolerances,
                "conclusion": f"{subject} {verb} this fixture's tolerances.",
                "cases": records,
            },
            output,
            indent=2,
            sort_keys=True,
        )
        output.write("\n")
    raise SystemExit(0 if meets_tolerances else 1)


if __name__ == "__main__":
    main()
