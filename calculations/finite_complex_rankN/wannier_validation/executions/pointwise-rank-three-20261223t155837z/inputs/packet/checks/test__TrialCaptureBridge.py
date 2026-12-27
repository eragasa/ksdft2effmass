"""Software controls. No numerical SVD or real capture runs in these tests."""

import shutil
from pathlib import Path

import pytest
from capture_trial import capture
from emit_replay import emit
from projectkoios.operators.reduction.projected_trial.initialization import (
    ProjectedTrialInitializationRequest,
    ProjectedTrialInitializationResult,
    ProjectedTrialInitializationSuccess,
    ProjectedTrialMatrix,
    ProjectedTrialRankLoss,
)
from trial_packet import digest

_PACKET = Path(__file__).resolve().parents[1]


class TestTrialCaptureBridge:
    def _software_capture(self, scratch: Path) -> tuple[Path, str, str]:
        plan_sha = digest((_PACKET / "plan.json").read_bytes())
        view = scratch / "capture-view"
        view.mkdir()
        shutil.copyfile(_PACKET / "plan.json", view / "plan.json")
        shutil.copytree(_PACKET / "inputs", view / "inputs")
        # A stand-in response supplied by this test, not an initializer return.
        literal = (_PACKET / "oracle/exact-reference.bin").read_bytes()
        trials = [
            (_PACKET / "inputs" / name).read_bytes()
            for name in ("trials-full-rank.bin", "trials-rank-loss.bin")
        ]
        calls: list[bytes] = []

        def prescribed(
            request: ProjectedTrialInitializationRequest,
        ) -> ProjectedTrialInitializationResult:
            assert (
                request.outer_frame.payload == (view / "inputs/outer.bin").read_bytes()
            )
            assert request.minimum_projection_singular_value == 0.5
            calls.append(request.trials.payload)
            if len(calls) == 1:
                return ProjectedTrialInitializationSuccess(
                    ProjectedTrialMatrix(4, 3, literal), 1.0
                )
            return ProjectedTrialRankLoss(0.0)

        run = scratch / "run"
        receipt = capture(view, plan_sha, run, prescribed, "software-control")
        assert not (view / "oracle").exists() and not (view / "controls").exists()
        assert calls == trials
        assert (run / "returned.bin").read_bytes() == literal
        assert {p.name for p in run.iterdir()} == {"capture.json", "returned.bin"}
        return run, plan_sha, digest(receipt.read_bytes())

    def test_capture_reads_only_caller_inputs_and_copies_return_bytes(
        self, tmp_path: Path
    ) -> None:
        self._software_capture(tmp_path)

    def test_replay_distinguishes_software_control_from_numerical_capture(
        self, tmp_path: Path
    ) -> None:
        run, plan_sha, receipt_sha = self._software_capture(tmp_path)
        output = tmp_path / "Replay.lean"
        with pytest.raises(ValueError, match="receipt does not match"):
            emit(_PACKET, plan_sha, run, receipt_sha, output, "numerical-capture")
        assert not output.exists()

    def test_replay_rejects_changed_return_before_writing_lean(
        self, tmp_path: Path
    ) -> None:
        run, plan_sha, receipt_sha = self._software_capture(tmp_path)
        changed = run / "returned.bin"
        bytes_before = changed.read_bytes()
        changed.write_bytes(bytes([bytes_before[0] ^ 1]) + bytes_before[1:])
        output = tmp_path / "Replay.lean"
        with pytest.raises(ValueError, match="artifact digest mismatch: returned.bin"):
            emit(_PACKET, plan_sha, run, receipt_sha, output, "software-control")
        assert not output.exists()

    def test_replay_embeds_exact_return_without_running_owner_again(
        self, tmp_path: Path
    ) -> None:
        run, plan_sha, receipt_sha = self._software_capture(tmp_path)
        output = tmp_path / "Replay.lean"
        emit(_PACKET, plan_sha, run, receipt_sha, output, "software-control")
        generated = output.read_text()
        declaration = generated.split("private def returnBytes : ByteArray := ⟨#[", 1)[
            1
        ].split("]⟩", 1)[0]
        assert (
            bytes(int(token, 16) for token in declaration.split(","))
            == (run / "returned.bin").read_bytes()
        )
        assert "-- software-control;" in generated and "@RETURN@" not in generated

    def test_capture_rejects_wrong_rank_outcome_instead_of_sealing_receipt(
        self, tmp_path: Path
    ) -> None:
        literal = (_PACKET / "oracle/exact-reference.bin").read_bytes()
        success = ProjectedTrialInitializationSuccess(
            ProjectedTrialMatrix(4, 3, literal), 1.0
        )
        run = tmp_path / "run"
        with pytest.raises(ValueError, match="rank-loss call did not reject"):
            capture(
                _PACKET,
                digest((_PACKET / "plan.json").read_bytes()),
                run,
                lambda _: success,
                "software-control",
            )
        assert not (run / "capture.json").exists()
