"""Capture two coefficient frames without opening the fixture oracle."""

import json
import os
import platform
import subprocess
import sys
from argparse import ArgumentParser
from collections.abc import Callable
from dataclasses import dataclass
from fractions import Fraction
from importlib import import_module
from inspect import getfile
from pathlib import Path
from struct import pack

from projectkoios.operators.reduction.outer_window.selection import (
    FrozenNeighborProjector,
    FrozenOuterWindowRequest,
    FrozenOuterWindowSelection,
    FrozenOuterWindowSelector,
)
from window_packet import (
    CASE_NAMES,
    CallerInputs,
    CaptureContext,
    CaptureReceipt,
    CaseReceipt,
    Plan,
    RunCase,
    RunKind,
    Runtime,
    RuntimeObservation,
    digest,
    read_artifact,
    read_inputs,
    read_plan,
    read_receipt,
)

type _Execute = Callable[[FrozenOuterWindowRequest], FrozenOuterWindowSelection]
type _Rows = tuple[tuple[complex, ...], ...]


def _dyadic(value: Fraction) -> float:
    binary = float(value)
    if Fraction.from_float(binary) != value:
        raise ValueError("input is not represented exactly in binary64")
    return binary


def _projector(entries: list[list[int]], denominator: int) -> _Rows:
    rows = [[0j] * 5 for _ in range(5)]
    seen: set[tuple[int, int]] = set()
    for row, col, real, imag in entries:
        if (row, col) in seen or not (0 <= row < 5 and 0 <= col < 5):
            raise ValueError("invalid or repeated neighbor entry")
        seen.add((row, col))
        rows[row][col] = complex(
            _dyadic(Fraction(real, denominator)), _dyadic(Fraction(imag, denominator))
        )
    return tuple(tuple(row) for row in rows)


def _requests(inputs: CallerInputs) -> tuple[FrozenOuterWindowRequest, ...]:
    coords, projectors = inputs["coordinates"], inputs["neighbor_projectors"]
    if (
        coords["ambient_basis"] != ["e1", "e2", "e3", "e4", "e5"]
        or coords["index_origin"] != 0
        or coords["basis_metric"] != "identity"
        or coords["window_columns"] != [0, 1, 2, 3]
        or coords["neighbor_comparison_maps"]
        != {"neighbor_u": "identity", "neighbor_v": "identity"}
        or coords["retained_rank"] != 3
        or projectors["denominator"] != 2
        or projectors["unlisted_entries"] != "zero"
        or projectors["entry_order"]
        != ["row", "column", "real_numerator", "imaginary_numerator"]
        or tuple(case["name"] for case in inputs["cases"]) != CASE_NAMES
    ):
        raise ValueError("unsupported Stage 2 caller coordinates or inputs")
    outer = tuple(
        tuple(complex(int(row == column)) for column in coords["window_columns"])
        for row in range(5)
    )
    neighbor_u = _projector(projectors["neighbor_u"], projectors["denominator"])
    neighbor_v = _projector(projectors["neighbor_v"], projectors["denominator"])
    return tuple(
        FrozenOuterWindowRequest(
            outer,
            (
                FrozenNeighborProjector(
                    neighbor_u, _dyadic(Fraction(case["weights"]["neighbor_u"]))
                ),
                FrozenNeighborProjector(
                    neighbor_v, _dyadic(Fraction(case["weights"]["neighbor_v"]))
                ),
            ),
            coords["retained_rank"],
        )
        for case in inputs["cases"]
    )


@dataclass(frozen=True, slots=True)
class RuntimeEvidence:
    macos_build: str
    linkage: bytes

    def checked_observation(self, runtime: Runtime) -> RuntimeObservation:
        if self.macos_build != runtime["macos_build"]:
            raise ValueError("macOS build does not match Stage 2 plan")
        linkage_sha = digest(self.linkage)
        if linkage_sha != runtime["backend_linkage_sha256"]:
            raise ValueError("declared Mach-O linkage does not match Stage 2 plan")
        return {"macos_build": self.macos_build, "backend_linkage_sha256": linkage_sha}


def _write_receipt(path: Path, receipt: CaseReceipt | CaptureReceipt) -> str:
    data = (json.dumps(receipt, indent=2, sort_keys=True) + "\n").encode()
    with path.open("xb") as output:
        output.write(data)
    return digest(data)


def _capture_case(
    run: Path, name: str, result: FrozenOuterWindowSelection, context: CaptureContext
) -> str:
    if type(result) is not FrozenOuterWindowSelection:
        raise TypeError("unexpected selector result type")
    frame = result.coefficient_frame
    if len(frame) != 4 or any(len(row) != 3 for row in frame):
        raise ValueError("unexpected coefficient frame extent")
    if len(result.eigenvalues_descending) != 4 or result.cutoff_gap is None:
        raise ValueError("unexpected window diagnostics")
    # Preserve the owner's column order and binary64 values without normalization.
    data = b"".join(
        pack("<dd", value.real, value.imag) for row in frame for value in row
    )
    filename = f"{name}.coefficients.bin"
    with (run / filename).open("xb") as output:
        output.write(data)
    frame_sha256 = digest(data)
    read_artifact(run / filename, frame_sha256, 192, exact_size=True)
    receipt: CaseReceipt = {
        **context,
        "case": {
            "name": name,
            "coefficient_file": filename,
            "coefficient_sha256": frame_sha256,
            "eigenvalues_hex": [value.hex() for value in result.eigenvalues_descending],
            "cutoff_gap_hex": result.cutoff_gap.hex(),
        },
    }
    return _write_receipt(run / f"{name}.case.json", receipt)


def capture(
    packet: Path,
    plan_sha256: str,
    run: Path,
    execute: _Execute,
    kind: RunKind,
    *,
    runtime_evidence: RuntimeEvidence | None = None,
) -> Path:
    """Seal each observed case before the next invocation; stop on failure."""
    packet = packet.resolve(strict=True)
    run = run.resolve()
    if run.is_relative_to(packet):
        raise ValueError("capture output must be outside the packet")
    plan = read_plan(packet, plan_sha256)
    inputs = read_inputs(packet, plan)
    requests = _requests(inputs)
    if (kind == "numerical-capture") != (runtime_evidence is not None):
        raise ValueError("only a numerical capture requires runtime evidence")
    observation = (
        runtime_evidence.checked_observation(plan["runtime"])
        if runtime_evidence is not None
        else None
    )
    context: CaptureContext = {
        "schema": 2,
        "kind": kind,
        "plan_sha256": plan_sha256,
        "owner_commit": plan["owner_commit"],
        "caller_input_sha256": plan["caller_inputs"]["sha256"],
        "runtime_checks": observation,
    }
    run.mkdir()
    if runtime_evidence is not None:
        with (run / "backend-linkage.txt").open("xb") as output:
            output.write(runtime_evidence.linkage)
    cases: list[RunCase] = []
    for name, request in zip(CASE_NAMES, requests, strict=True):
        if cases and cases[-1]["status"] != "captured":
            cases.append(
                {
                    "name": name,
                    "status": "not_attempted",
                    "case_receipt_sha256": None,
                    "error": None,
                }
            )
            continue
        try:
            result = execute(request)
            if read_inputs(packet, plan) != inputs:
                raise ValueError("caller inputs changed during capture")
            case_sha256 = _capture_case(run, name, result, context)
        except Exception as error:  # noqa: BLE001 - record failure at the caller boundary
            # Stop the run without hiding a previously captured case or retrying.
            cases.append(
                {
                    "name": name,
                    "status": "failed",
                    "case_receipt_sha256": None,
                    "error": f"{type(error).__name__}: {error}"[:512],
                }
            )
        else:
            cases.append(
                {
                    "name": name,
                    "status": "captured",
                    "case_receipt_sha256": case_sha256,
                    "error": None,
                }
            )
    receipt: CaptureReceipt = {
        **context,
        "status": "completed"
        if all(item["status"] == "captured" for item in cases)
        else "incomplete",
        "cases": cases,
    }
    output_path = run / "capture.json"
    _write_receipt(output_path, receipt)
    return output_path


def _preflight(packet: Path, owner: Path, plan: Plan) -> RuntimeEvidence:
    runtime = plan["runtime"]
    if "numpy" in sys.modules or any(
        os.environ.get(k) != v for k, v in runtime["environment"].items()
    ):
        raise ValueError("check thread configuration before loading NumPy")
    if any(key.startswith(("DYLD_", "LD_")) for key in os.environ):
        raise ValueError("capture does not admit dynamic-loader environment overrides")
    macos_build = subprocess.check_output(
        ["/usr/bin/sw_vers", "-buildVersion"], text=True
    ).strip()
    if macos_build != runtime["macos_build"]:
        raise ValueError("macOS build does not match Stage 2 plan")
    if (
        platform.machine(),
        sys.byteorder,
        platform.mac_ver()[0],
        platform.python_version(),
    ) != (
        runtime["machine"],
        runtime["byte_order"],
        runtime["macos"],
        runtime["python"],
    ) or digest(Path(sys.executable).resolve(strict=True).read_bytes()) != runtime[
        "python_executable_sha256"
    ]:
        raise ValueError("Python runtime does not match Stage 2 plan")
    revision = subprocess.check_output(
        ["git", "-C", str(owner), "rev-parse", "HEAD"], text=True
    ).strip()
    status = subprocess.check_output(
        ["git", "-C", str(owner), "status", "--porcelain"], text=True
    )
    owner_module = (
        owner / "python/src/projectkoios/operators/reduction/outer_window/selection.py"
    )
    if (
        revision != plan["owner_commit"]
        or status
        or Path(getfile(FrozenOuterWindowSelector)).resolve() != owner_module
    ):
        raise ValueError("selector not loaded from the pinned clean owner checkout")
    for name in (
        "window_packet.py",
        "capture_window.py",
        "numpy_outer_window_eigensolver.py",
    ):
        read_artifact(packet / "sources" / name, plan["sources"][name], 16_384)

    import numpy as np

    eigh = import_module("numpy.linalg._umath_linalg")
    array = import_module("numpy._core._multiarray_umath")
    if (
        np.__version__ != runtime["numpy"]
        or digest(Path(eigh.__file__ or "").read_bytes())
        != runtime["eigh_extension_sha256"]
        or digest(Path(array.__file__ or "").read_bytes())
        != runtime["array_extension_sha256"]
    ):
        raise ValueError("NumPy runtime does not match Stage 2 plan")
    linkage = subprocess.check_output(["/usr/bin/otool", "-L", eigh.__file__ or ""])
    evidence = RuntimeEvidence(macos_build, linkage)
    evidence.checked_observation(runtime)
    return evidence


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--execute",
        action="store_true",
        required=True,
        help="opt in only after run authorization",
    )
    parser.add_argument("--owner", type=Path, required=True)
    parser.add_argument("--plan-sha256", required=True)
    parser.add_argument("--run-dir", type=Path, required=True)
    args = parser.parse_args()
    packet = Path(__file__).resolve().parents[1]
    plan = read_plan(packet, args.plan_sha256)
    runtime_evidence = _preflight(packet, args.owner.resolve(strict=True), plan)
    from numpy_outer_window_eigensolver import NumPyOuterWindowEigensolver

    result = capture(
        packet,
        args.plan_sha256,
        args.run_dir,
        FrozenOuterWindowSelector(NumPyOuterWindowEigensolver()).execute,
        "numerical-capture",
        runtime_evidence=runtime_evidence,
    )
    checksum = digest(result.read_bytes())
    summary = read_receipt(result.parent, checksum)
    print(f"{checksum}  {result}")
    if summary["status"] != "completed":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
