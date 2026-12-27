"""Capture two pointwise outcomes; this process opens no oracle or control data."""

import json
import platform
import subprocess
import sys
from argparse import ArgumentParser
from collections.abc import Callable
from importlib import import_module
from inspect import getfile
from os import environ
from pathlib import Path

from projectkoios.operators.reduction.projected_trial.initialization import (
    ProjectedTrialInitializationRequest,
    ProjectedTrialInitializationResult,
    ProjectedTrialInitializationSuccess,
    ProjectedTrialInitializer,
    ProjectedTrialMatrix,
    ProjectedTrialRankLoss,
)
from trial_packet import (
    CaptureKind,
    CaptureReceipt,
    Plan,
    TrialArtifact,
    digest,
    read_plan,
)

type _Execute = Callable[
    [ProjectedTrialInitializationRequest], ProjectedTrialInitializationResult
]


def capture(
    packet: Path, plan_sha256: str, run: Path, execute: _Execute, kind: CaptureKind
) -> Path:
    """Write a receipt only after both outcomes are observed and inputs rechecked."""
    packet = packet.resolve(strict=True)
    run = run.resolve()
    if run.is_relative_to(packet):
        raise ValueError("capture output must be outside the sealed packet")
    plan = read_plan(packet, plan_sha256)
    names = ("outer.bin", "trials-full-rank.bin", "trials-rank-loss.bin")
    artifacts = tuple(
        TrialArtifact(packet / "inputs" / name, plan["inputs"][name]) for name in names
    )
    initial = tuple(artifact.read(192, exact_size=True) for artifact in artifacts)
    outer, trials_full, trials_deficient = (
        ProjectedTrialMatrix(4, 3, data) for data in initial
    )
    floor = plan["rank_floor"]
    run.mkdir(exist_ok=False)

    positive = execute(ProjectedTrialInitializationRequest(outer, trials_full, floor))
    if tuple(artifact.read(192, exact_size=True) for artifact in artifacts) != initial:
        raise ValueError("input changed after full-rank call")
    if not isinstance(positive, ProjectedTrialInitializationSuccess):
        raise TypeError("full-rank call did not return nominal success")
    if (positive.frame.row_count, positive.frame.column_count) != (
        4,
        3,
    ) or positive.minimum_projected_singular_value < floor:
        raise ValueError(
            "full-rank result has unexpected shape or is inconsistent with admission"
        )
    returned = positive.frame.payload
    with (run / "returned.bin").open("xb") as stream:
        stream.write(returned)

    negative = execute(
        ProjectedTrialInitializationRequest(outer, trials_deficient, floor)
    )
    if tuple(artifact.read(192, exact_size=True) for artifact in artifacts) != initial:
        raise ValueError("input changed after rank-loss call")
    if (
        not isinstance(negative, ProjectedTrialRankLoss)
        or not negative.minimum_projected_singular_value < floor
    ):
        raise ValueError(
            "rank-loss call did not reject below the declared floor without a frame"
        )
    returned_sha = digest(returned)
    TrialArtifact(run / "returned.bin", returned_sha).read(192, exact_size=True)
    receipt: CaptureReceipt = {
        "schema_version": 1,
        "kind": kind,
        "plan_sha256": plan_sha256,
        "owner_commit": plan["owner_commit"],
        "full_rank_outcome": "success",
        "full_rank_minimum_hex": positive.minimum_projected_singular_value.hex(),
        "actual_frame_sha256": returned_sha,
        "rank_loss_outcome": "projected_rank_loss",
        "rank_loss_minimum_hex": negative.minimum_projected_singular_value.hex(),
    }
    result_path = run / "capture.json"
    with result_path.open("x", encoding="utf-8") as stream:
        json.dump(receipt, stream, indent=2, sort_keys=True)
        stream.write("\n")
    return result_path


def _runtime_preflight(packet: Path, owner: Path, plan: Plan) -> None:
    runtime = plan["candidate_runtime"]
    expected_env = runtime["required_future_environment"]
    if any(environ.get(key) != value for key, value in expected_env.items()):
        raise ValueError("set the specified thread environment before starting capture")
    if "numpy" in sys.modules:
        raise ValueError("NumPy loaded before capture preflight")
    if (
        platform.machine(),
        platform.mac_ver()[0],
        platform.python_version(),
        sys.byteorder,
    ) != (
        runtime["machine"],
        runtime["macos"],
        runtime["python"],
        runtime["byte_order"],
    ):
        raise ValueError("runtime does not match the sealed plan")
    if (
        digest(Path(sys.executable).resolve(strict=True).read_bytes())
        != runtime["python_executable_sha256"]
    ):
        raise ValueError("Python executable digest mismatch")
    rev = subprocess.check_output(
        ["git", "-C", str(owner), "rev-parse", "HEAD"], text=True
    ).strip()
    dirty = subprocess.check_output(
        ["git", "-C", str(owner), "status", "--porcelain"], text=True
    )
    owner_file = (
        owner
        / "python/src/projectkoios/operators/reduction/projected_trial/initialization.py"
    )
    if (
        rev != plan["owner_commit"]
        or dirty
        or Path(getfile(ProjectedTrialInitializer)).resolve() != owner_file
    ):
        raise ValueError(
            "initializer is not loaded from the pinned clean owner checkout"
        )
    for source in (
        "capture_trial.py",
        "trial_packet.py",
        "numpy_projected_trial_svd.py",
    ):
        TrialArtifact(packet / "sources" / source, plan["sources"][source]).read(16_384)
    import numpy as np

    _multiarray_umath = import_module("numpy._core._multiarray_umath")
    _umath_linalg = import_module("numpy.linalg._umath_linalg")
    if (
        np.__version__ != runtime["numpy"]
        or digest(Path(_umath_linalg.__file__ or "").read_bytes())
        != runtime["lapack_extension_sha256"]
        or digest(Path(_multiarray_umath.__file__ or "").read_bytes())
        != runtime["multiarray_extension_sha256"]
    ):
        raise ValueError("NumPy or linked-extension digest mismatch")


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--execute",
        action="store_true",
        required=True,
        help="opt in only after the two actual calls are authorized",
    )
    parser.add_argument("--plan-sha256", required=True)
    parser.add_argument("--owner", type=Path, required=True)
    parser.add_argument("--run-dir", type=Path, required=True)
    args = parser.parse_args()
    packet = Path(__file__).resolve().parents[1]
    plan = read_plan(packet, args.plan_sha256)
    _runtime_preflight(packet, args.owner.resolve(strict=True), plan)
    from numpy_projected_trial_svd import NumPyProjectedTrialSVD

    receipt = capture(
        packet,
        args.plan_sha256,
        args.run_dir,
        ProjectedTrialInitializer(NumPyProjectedTrialSVD()).execute,
        "numerical-capture",
    )
    print(f"{digest(receipt.read_bytes())}  {receipt}")


if __name__ == "__main__":
    main()
