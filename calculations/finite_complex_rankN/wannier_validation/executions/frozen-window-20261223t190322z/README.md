# Frozen outer-window selection on two synthetic inputs

On 2026-12-23 at 19:03:22–19:03:23 UTC, the pinned pointwise selector ran once on each of two frozen inputs, gapped first and tied second, without retries. Both cases use an ambient space of dimension five, a four-dimensional window, and retained rank three. The two 192-byte returns store the original window-coordinate frames as row-major little-endian binary64 real/imaginary pairs. No normalization or reordering was applied.

Both returns met the predeclared \(2^{-36}\) tolerances. Norms and absolute score errors below are rounded for display; the zero entries are exact.

| Case | Gram defect (Frobenius norm) | Absolute trace-score error | Frame-product deviation from the reference projector (Frobenius norm) |
| --- | ---: | ---: | ---: |
| Gapped | 1.773e-16 | 1.330e-16 | 1.773e-16 |
| Tied cutoff | 0 | 0 | Not applicable |

The independent rational verifier evaluated the decoded frame \(\widehat C\). It compared \(\widehat C\widehat C^\dagger\) with the reference projector only in the gapped case. That product need not be a projector. The exact gaps were \(1/2\) and \(0\); the backend gap estimates were recorded but did not decide acceptance. The tied case has no unique reference projector.

## Evidence and source

1. The [pre-call packet](inputs/precall-packet/README.md) fixes the [caller inputs](inputs/precall-packet/inputs/cases.json), [fixture and tolerances](inputs/precall-packet/oracle/fixture.json), and [runtime and source plan](inputs/precall-packet/plan.json). Its checks are preparation evidence, not results of the two calls.
2. The original [capture](results/original-execution/run/capture.json) binds the [gapped](results/original-execution/run/gapped.coefficients.bin) and [tied](results/original-execution/run/tied_cutoff.coefficients.bin) frames through their case receipts. The original [rational report](results/original-execution/verification/pair.json) retains exact values. The original execution used local Python 3.14.6 and NumPy 2.5.1 with a declared Apple Accelerate linkage; this is not a measurement of loaded libraries or thread use.
3. The later [Lean replay](verification/historical-consumer-replay/ReplayKSD.lean) uses the exact saved frame words. The exact range witnesses reach scores \(21/8\) and \(9/4\), respectively. Separate claims establish the rounded-frame bounds above, including the raw frame-product deviation for the gapped case and no projector comparison at the tie. The witnesses do not replace the saved frames. The [historical log](verification/historical-consumer-replay/replay-final.log) is from the original consumer replay; the accompanying upstream receipt describes a larger private packet, only a subset of which is retained here.
4. On 2026-12-24 at 02:25:24–02:25:46 UTC, a [separate replay](verification/clean-checkpoint/ksd-replay.log) checked all 22 claims against the isolated Formal checkpoint sources, using only `propext`, `Classical.choice`, and `Quot.sound`. The [local citation](verification/clean-checkpoint/checkpoint-citation.json) identifies commit `6af285c4203f5da5debe14a69c7996626ee7f32b`, the checker and its soundness theorem, and the toolchain and lock hashes. All 269 owned Lean source files in that commit match the historical replay inventory. The logs are byte-identical but describe different invocations. The commit is locally retrievable; public availability is not established.

[Execution metadata](execution.json) distinguishes capture, verification, and later retention. [Provenance](provenance.json) and the [input/replay crosswalk](input-and-replay-crosswalk.json) bind the file identities. The two nested original checksum inventories apply only within their directories. This bundle's [checksum inventory](SHA256SUMS) covers the retained files, not omitted upstream scratch artifacts.

Retention checked the original bytes, the literal readback, and the committed checker identities. It did not rerun the selector or Lean. This is compact pilot evidence, not an Architecture v3 final seal or a publication package. It does not establish generic eigensolver correctness, mesh behavior, Wannier90 agreement, or physical validity.
