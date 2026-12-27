# Rank-three exact-root initialization fixture, version 1

**Evidence:** One local Lean replay of authored synthetic words. This is not a numerical run of the KSD caller, a comparison with Wannier90, or material validation.

[`RankThreeExactRoot.lean`](RankThreeExactRoot.lean) is the fixture and its replay source. It fixes a dimensionless, ordered orthonormal ambient basis of dimension four, a three-column outer frame, three ordered trials, an exact Gram root, and an independently specified reference frame. Each complex entry is represented by two logical binary64 words, real then imaginary; the arrays are row-major. No byte-order or runtime array-layout claim is made. The [protocol](../../index.md#stage-1--projected-trial-initialization) gives the matrix construction. The expected results and budgets were fixed in the fixture before execution.

| Control | Fixed squared frame-error budget | Expected and observed checker result |
| --- | ---: | --- |
| Exact reference frame `BU`, with root floor one | `0` | Accept; by soundness the decoded candidate equals the Löwdin frame for these inputs. |
| Third trial replaced by the ambient direction `e3` | `0` | Reject; an ambient minor is nonzero, but the projected Gram has a null vector. |
| First reference column negated | `0` | Reject, even though the Gram matrix and projector are unchanged. |
| First reference column perturbed by `e3/16` | `5/256` and `4/256` | Accept at equality and reject at the lower budget; the squared reconstruction residual is `5/256` and the certified root floor is one. |

## Replay receipt

On 2026-12-23, a detached local Formal checkout at `cab1641f4295c5dfad03cbe69fbc662005311946` built `ProjectKoios.Numerics.Certificates.SMVInitialization` with warnings treated as errors (6,437 jobs, using a local dependency cache). The checkout and all twelve dependency sources were checked against the locked revisions. The build and replay ran with network access denied. With Lean 4.36.0 (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, arm64 macOS) and Lake 5.0.0, the replay exited zero with warnings treated as errors. All ten declarations in [`replay-output.txt`](replay-output.txt) depend only on `propext`, `Classical.choice`, and `Quot.sound`. The copied fixture used for replay had the same digest before and after the run.

| Bound input or output | SHA-256 |
| --- | --- |
| `RankThreeExactRoot.lean` | `54579b8f2aa2ea7755c0cdd80584176a726c4bebb672515efe0785857149fb6c` |
| `replay-output.txt` | `2f75eece5a79688ce227b9b575d3f55326edbe5ce1f9e3d7abf609d8beca476f` |
| Formal `lake-manifest.json` | `fff35edf49c676528d86bf7de2b6a3f8825d2f9d751e887a3ebb4ed1ceb5b194` |
| Formal `lean-toolchain` | `582a63f8f9c5128067b688778c1051cf1464c3ca9d57b9325025c051c29b774a` |

To reproduce locally, use an isolated checkout at the Formal revision above with its locked dependencies and toolchain already available. From the Formal root, substitute the absolute path to the unchanged KSD fixture:

```sh
LEAN_NUM_THREADS=1 lake --no-cache --wfail build ProjectKoios.Numerics.Certificates.SMVInitialization
lake env lean -j 1 -DwarningAsError=true /absolute/path/to/RankThreeExactRoot.lean
```

The checker is Formal's `Certificate.check`; `NUMERICS-SMV-INIT-THM-001` (`Certificate.check_sound`) is applied to the accepted words. Formal's integrated validation is `AUD-VAL-229`; the original `AUD-VAL-203` record is qualified in `docs/audit/wannier-isolated-history.md`. The older untracked KSD protocol draft cited there has not been recovered. This version is a new binding, not a replacement for the missing historical bytes. It does not authenticate production caller inputs or evaluate the mesh and rank checks.
