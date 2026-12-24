# Stage 2 frozen outer window: two pointwise returns

On 2026-12-23 at 19:03:22–19:03:23 UTC, the pinned capture called the selector once on each synthetic case, gapped first and tied second, with no retry. This was a local, network-denied run on arm64 with Python 3.14.6, NumPy 2.5.1, macOS 26.5.1 build `25F80`, and `VECLIB_MAXIMUM_THREADS=1`. The NumPy eigensolver extension's checked Mach-O report declares an Apple Accelerate dependency; this does not measure loaded images or thread use.

Both captured frames met the unchanged fixture tolerances. The table shows norms and absolute score errors (rounded for display; zero entries are exact). Each applicable tolerance is \(2^{-36}\).

| Case | Gram defect (Frobenius norm) | Absolute trace-score error | Frame-product deviation from the reference projector (Frobenius norm) |
| --- | ---: | ---: | ---: |
| Gapped | 1.773e-16 | 1.330e-16 | 1.773e-16 |
| Tied cutoff | 0 | 0 | Not applicable |

The exact fixture gaps were `1/2` and `0`, respectively; the recorded backend cutoff estimates happened to give the same values. The independent verifier used exact rational arithmetic on the original binary64 frames, with site packages disabled. Both separate case reports and the paired replay passed. The checks do not establish exact optimality, generic eigensolver correctness, mesh behavior, Wannier90 agreement, or physical validity.

- Pre-call packet: `../outer-window-capture-readiness.q9GeMR/packet/`; plan SHA-256 `8ac15af19045f98ef9100e18f7d02fa8da865497ab08accce2ce336b8e55494b`; manifest SHA-256 `bd4c727b5cd3531940b79407d95610d4716aef52780181863aa06f42be9ca85f`.
- Selector commit: `8d0ef5ee92f703685b7093ac5feee654a5be5711`.
- [`run/capture.json`](run/capture.json) binds the two case receipts and untouched coefficient payloads; summary digest `a953a09cb9d744a86cbda881ec302f45d90636d21b976c57e8bfc267ed5dc1e8`.
- Independent reports: [`gapped`](verification/gapped.json), [`tied cutoff`](verification/tied_cutoff.json), and [`pair`](verification/pair.json). The reports retain exact rational errors. [`SHA256SUMS`](SHA256SUMS) covers the capture and verification files.

No repository files or pre-call artifacts were changed. This is the local execution record, not a repository retention or publication decision.
