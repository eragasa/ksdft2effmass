"""Emit a Lean replay of sealed input and return bytes without loading the owner."""

from argparse import ArgumentParser
from math import isfinite
from pathlib import Path

from trial_packet import CaptureKind, TrialArtifact, digest, read_plan, read_receipt


def emit(
    packet: Path,
    plan_sha256: str,
    run: Path,
    receipt_sha256: str,
    destination: Path,
    kind: CaptureKind,
) -> None:
    """Check byte identities and write one new Lean source; do not run Lean."""
    packet = packet.resolve(strict=True)
    if destination.resolve().is_relative_to(packet):
        raise ValueError("generated replay must be outside the sealed packet")
    plan = read_plan(packet, plan_sha256)
    for source in ("emit_replay.py", "trial_packet.py"):
        TrialArtifact(packet / "sources" / source, plan["sources"][source]).read(16_384)
    receipt = read_receipt(run, receipt_sha256)
    if (
        receipt["plan_sha256"] != plan_sha256
        or receipt["owner_commit"] != plan["owner_commit"]
        or receipt["kind"] != kind
        or receipt["full_rank_outcome"] != "success"
        or receipt["rank_loss_outcome"] != "projected_rank_loss"
    ):
        raise ValueError(
            "capture receipt does not match the requested plan and outcomes"
        )
    high = float.fromhex(receipt["full_rank_minimum_hex"])
    low = float.fromhex(receipt["rank_loss_minimum_hex"])
    if not (isfinite(high) and isfinite(low) and 0 <= low < plan["rank_floor"] <= high):
        raise ValueError("capture diagnostics do not match the declared rank floor")
    returned = TrialArtifact(run / "returned.bin", receipt["actual_frame_sha256"]).read(
        192, exact_size=True
    )
    template = (
        TrialArtifact(
            packet / "sources/replay-template.lean",
            plan["sources"]["replay-template.lean"],
        )
        .read(16_384)
        .decode("utf-8")
    )
    # This independent phase opens evidence that capture must not consume.
    TrialArtifact(
        packet / "oracle/exact-reference.bin", plan["oracle"]["exact-reference.bin"]
    ).read(192, exact_size=True)
    blobs = {
        "OUTER": TrialArtifact(
            packet / "inputs/outer.bin", plan["inputs"]["outer.bin"]
        ).read(192, exact_size=True),
        "TRIALS": TrialArtifact(
            packet / "inputs/trials-full-rank.bin",
            plan["inputs"]["trials-full-rank.bin"],
        ).read(192, exact_size=True),
        "DEFICIENT": TrialArtifact(
            packet / "inputs/trials-rank-loss.bin",
            plan["inputs"]["trials-rank-loss.bin"],
        ).read(192, exact_size=True),
        "RETURN": returned,
        "ROOT": TrialArtifact(
            packet / "oracle/exact-root.bin", plan["oracle"]["exact-root.bin"]
        ).read(144, exact_size=True),
        "FLIP": TrialArtifact(
            packet / "controls/sign-flipped-reference.bin",
            plan["controls"]["sign-flipped-reference.bin"],
        ).read(192, exact_size=True),
    }
    for key, data in blobs.items():
        marker = f"@{key}@"
        if template.count(marker) != 1:
            raise ValueError(f"missing or duplicate replay marker: {key}")
        rows = ",\n  ".join(
            ", ".join(f"0x{byte:02x}" for byte in data[start : start + 16])
            for start in range(0, len(data), 16)
        )
        template = template.replace(marker, rows)
    identities = "\n".join(f"-- {key}: {digest(data)}" for key, data in blobs.items())
    with destination.open("x", encoding="utf-8") as out:
        out.write(
            f"-- {kind}; Formal {plan['formal_commit']}; plan {plan_sha256}; receipt {receipt_sha256}\n{identities}\n{template}"
        )


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--plan-sha256", required=True)
    parser.add_argument("--receipt-sha256", required=True)
    parser.add_argument("--run-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    emit(
        Path(__file__).resolve().parents[1],
        args.plan_sha256,
        args.run_dir,
        args.receipt_sha256,
        args.output,
        "numerical-capture",
    )


if __name__ == "__main__":
    main()
