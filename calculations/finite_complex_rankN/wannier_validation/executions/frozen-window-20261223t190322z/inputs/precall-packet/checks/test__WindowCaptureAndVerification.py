"""Stand-in coefficient returns exercise transport and exact verification only."""

import shutil
from math import sqrt
from pathlib import Path
from struct import pack

import pytest
from capture_window import RuntimeEvidence, capture
from projectkoios.operators.reduction.outer_window.selection import (
    FrozenOuterWindowRequest,
    FrozenOuterWindowSelection,
)
from verify_window import verify, verify_case
from window_packet import digest, read_plan, read_receipt

type _Rows = tuple[tuple[complex, ...], ...]
_PACKET = Path(__file__).resolve().parents[1]


class TestWindowCaptureAndVerification:
    def _frame(self, line_sign: int) -> _Rows:
        h = 1 / sqrt(2)
        return (
            (complex(-0.0, 0.0), 1, 0),
            (1, 0, 0),
            (0, 0, h),
            (0, 0, line_sign * 1j * h),
        )

    def _mock_capture(
        self,
        scratch: Path,
        gapped: _Rows,
        tied: _Rows,
        *,
        tied_third_estimate: float = 0.5,
    ) -> tuple[Path, str, str]:
        plan_sha256 = digest((_PACKET / "plan.json").read_bytes())
        view = scratch / "caller-view"
        view.mkdir()
        shutil.copyfile(_PACKET / "plan.json", view / "plan.json")
        shutil.copytree(_PACKET / "inputs", view / "inputs")
        observed_weights: list[tuple[float, ...]] = []
        responses = iter(
            (
                FrozenOuterWindowSelection(gapped, (1.0, 0.875, 0.75, 0.25)),
                FrozenOuterWindowSelection(tied, (1.0, 0.75, tied_third_estimate, 0.5)),
            )
        )

        def prescribed(request: FrozenOuterWindowRequest) -> FrozenOuterWindowSelection:
            assert len(request.outer_frame) == 5 and len(request.outer_frame[0]) == 4
            assert request.retained_rank == 3
            observed_weights.append(
                tuple(neighbor.weight for neighbor in request.neighbors)
            )
            return next(responses)

        run = scratch / "run"
        result = capture(view, plan_sha256, run, prescribed, "software-control")
        assert observed_weights == [(0.75, 0.25), (0.5, 0.5)]
        assert not (view / "oracle").exists()
        return run, plan_sha256, digest(result.read_bytes())

    @pytest.mark.parametrize("tied_sign", [1, -1])
    def test__WindowCaptureAndVerification__accepts_either_tied_line_without_using_reference_projector(
        self, tmp_path: Path, tied_sign: int
    ) -> None:
        gapped, tied = self._frame(1), self._frame(tied_sign)
        run, plan, receipt = self._mock_capture(tmp_path, gapped, tied)
        checks = verify(_PACKET, plan, run, receipt, "software-control")
        assert checks[0]["meets_fixture_tolerances"]
        assert checks[0]["reference_projector_check"] == "passed"
        assert checks[0]["exact_fixture_cutoff_gap"] == "1/2"
        assert checks[1]["meets_fixture_tolerances"]
        assert checks[1]["reference_projector_check"] == "not_applicable"
        assert checks[1]["frame_product_deviation_squared"] is None
        for name, frame in (("gapped", gapped), ("tied_cutoff", tied)):
            expected = b"".join(
                pack("<dd", z.real, z.imag) for row in frame for z in row
            )
            actual = (run / f"{name}.coefficients.bin").read_bytes()
            assert actual == expected and actual[:8] == pack("<d", -0.0)

    def test__WindowCaptureAndVerification__reports_backend_gap_without_using_it_as_the_fixture_gap(
        self, tmp_path: Path
    ) -> None:
        gap_estimate = 2.0**-40
        run, plan, receipt = self._mock_capture(
            tmp_path,
            self._frame(1),
            self._frame(-1),
            tied_third_estimate=0.5 + gap_estimate,
        )
        _, tied = verify(_PACKET, plan, run, receipt, "software-control")
        assert tied["exact_fixture_cutoff_gap"] == "0"
        assert tied["backend_cutoff_gap_estimate_hex"] == gap_estimate.hex()
        assert tied["reference_projector_check"] == "not_applicable"
        assert tied["meets_fixture_tolerances"]

    def test__WindowCaptureAndVerification__rejects_opposite_gapped_line(
        self, tmp_path: Path
    ) -> None:
        run, plan, receipt = self._mock_capture(
            tmp_path, self._frame(-1), self._frame(1)
        )
        result, _ = verify(_PACKET, plan, run, receipt, "software-control")
        assert result["gram_pass"]
        assert (
            not result["score_pass"] and result["reference_projector_check"] == "failed"
        )
        assert not result["meets_fixture_tolerances"]

    def test__WindowCaptureAndVerification__checks_gapped_projector_separately_from_score(
        self, tmp_path: Path
    ) -> None:
        delta = 2.0**-22
        h = 1 / sqrt(2 * (1 + delta**2))
        mixed = (
            (0, 1, 0),
            (1, 0, 0),
            (0, 0, (1 + delta) * h),
            (0, 0, (1 - delta) * 1j * h),
        )
        run, plan, receipt = self._mock_capture(tmp_path, mixed, self._frame(1))
        result, _ = verify(_PACKET, plan, run, receipt, "software-control")
        assert result["gram_pass"] and result["score_pass"]
        assert result["reference_projector_check"] == "failed"
        assert not result["meets_fixture_tolerances"]

    def test__WindowCaptureAndVerification__rejects_nonorthonormal_return(
        self, tmp_path: Path
    ) -> None:
        scaled = tuple(tuple(2 * z for z in row) for row in self._frame(1))
        run, plan, receipt = self._mock_capture(tmp_path, self._frame(1), scaled)
        _, result = verify(_PACKET, plan, run, receipt, "software-control")
        assert not result["gram_pass"] and not result["meets_fixture_tolerances"]

    def test__WindowCaptureAndVerification__rejects_changed_coefficient_bytes(
        self, tmp_path: Path
    ) -> None:
        run, plan, receipt = self._mock_capture(
            tmp_path, self._frame(1), self._frame(-1)
        )
        path = run / "gapped.coefficients.bin"
        data = path.read_bytes()
        path.write_bytes(bytes([data[0] ^ 1]) + data[1:])
        with pytest.raises(
            ValueError, match="artifact digest mismatch: gapped.coefficients.bin"
        ):
            verify(_PACKET, plan, run, receipt, "software-control")

    def test__WindowCaptureAndVerification__verifies_first_case_after_second_fails(
        self, tmp_path: Path
    ) -> None:
        plan_sha = digest((_PACKET / "plan.json").read_bytes())
        run = tmp_path / "run"
        calls = 0

        def fail_second(_: FrozenOuterWindowRequest) -> FrozenOuterWindowSelection:
            nonlocal calls
            calls += 1
            if calls == 2:
                assert (run / "gapped.case.json").is_file()
                raise ArithmeticError("stand-in backend failure")
            return FrozenOuterWindowSelection(self._frame(1), (1.0, 0.875, 0.75, 0.25))

        summary = capture(_PACKET, plan_sha, run, fail_second, "software-control")
        summary_sha = digest(summary.read_bytes())
        record = read_receipt(run, summary_sha)
        assert calls == 2 and record["status"] == "incomplete"
        assert [case["status"] for case in record["cases"]] == ["captured", "failed"]
        assert (
            record["cases"][1]["error"] == "ArithmeticError: stand-in backend failure"
        )
        first_sha = record["cases"][0]["case_receipt_sha256"]
        assert first_sha is not None
        assert not (run / "tied_cutoff.coefficients.bin").exists()
        with pytest.raises(
            ValueError, match="incomplete capture cannot verify as a pair"
        ):
            verify(_PACKET, plan_sha, run, summary_sha, "software-control")
        first = verify_case(
            _PACKET, plan_sha, run, "gapped", first_sha, "software-control"
        )
        assert first["meets_fixture_tolerances"]

    def test__WindowCaptureAndVerification__marks_second_case_not_attempted_after_first_fails(
        self, tmp_path: Path
    ) -> None:
        run = tmp_path / "run"
        plan_sha = digest((_PACKET / "plan.json").read_bytes())
        calls = 0

        def fail_first(_: FrozenOuterWindowRequest) -> FrozenOuterWindowSelection:
            nonlocal calls
            calls += 1
            raise ArithmeticError("stand-in backend failure")

        summary = capture(_PACKET, plan_sha, run, fail_first, "software-control")
        record = read_receipt(run, digest(summary.read_bytes()))
        assert calls == 1 and record["status"] == "incomplete"
        assert [case["status"] for case in record["cases"]] == [
            "failed",
            "not_attempted",
        ]
        assert list(run.iterdir()) == [summary]

    def test__RuntimeEvidence__checked_observation_rejects_changed_os_build(
        self,
    ) -> None:
        plan = read_plan(_PACKET, digest((_PACKET / "plan.json").read_bytes()))
        linkage = (_PACKET / "checks/backend-linkage.txt").read_bytes()
        with pytest.raises(ValueError, match="macOS build does not match"):
            RuntimeEvidence("wrong-build", linkage).checked_observation(plan["runtime"])

    def test__RuntimeEvidence__checked_observation_rejects_changed_linkage(
        self,
    ) -> None:
        plan = read_plan(_PACKET, digest((_PACKET / "plan.json").read_bytes()))
        linkage = (_PACKET / "checks/backend-linkage.txt").read_bytes()
        build = plan["runtime"]["macos_build"]
        assert (
            RuntimeEvidence(build, linkage).checked_observation(plan["runtime"])[
                "macos_build"
            ]
            == build
        )
        with pytest.raises(ValueError, match="Mach-O linkage does not match"):
            RuntimeEvidence(build, linkage + b"changed").checked_observation(
                plan["runtime"]
            )

    def test__WindowCaptureAndVerification__does_not_admit_mock_capture_as_numerical(
        self, tmp_path: Path
    ) -> None:
        run, plan, receipt = self._mock_capture(
            tmp_path, self._frame(1), self._frame(-1)
        )
        with pytest.raises(ValueError, match="run kind"):
            verify(_PACKET, plan, run, receipt, "numerical-capture")
