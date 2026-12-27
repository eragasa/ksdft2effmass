# Pointwise rank-three initialization and caller verification

**Execution:** `pointwise-rank-three-20261223t155837z`. Completed local synthetic run with byte-preserved evidence. This receipt is not a release, publication version, material-validation result, or a sealed general-purpose campaign package.

The [frozen plan](inputs/packet/plan.json) orders two calls to the pinned `ProjectedTrialInitializer.execute`. The positive input has full projected rank; for the negative input the third trial projects to zero. The synthetic rank floor was `1/2` and the positive squared frame-error budget was `2^-80`. Neither was changed after capture.

| Case | Observed behavior | Independent check |
| --- | --- | --- |
| Full rank | Success; estimated minimum singular value `0x1.fffffffffffffp-1`. The call returned one 192-byte frame. | Lean decoded the exact returned bytes and proved squared Frobenius error at most `2^-80` relative to the exact ordered Löwdin frame for those inputs. |
| Projected rank loss | The same callable reported projected rank loss with estimated minimum `0x0.0p+0` and returned no frame. | A separate exact check rejects the deficient inputs. That check is not the evidence that the numerical caller rejected; the observed outcome is in the capture record. |

## Evidence chain

1. [`inputs/packet/`](inputs/packet/README.md) is the exact pre-call packet, including the authored words, separate oracle and negative control, protocol, adapter, capture code and independent replay generator. The packet also contains earlier software-only checks; those are not the numerical results below.
2. [`results/capture.json`](results/capture.json) records both outcomes and binds `results/returned.bin` to the plan. The latter is the untouched numerical frame; there is no frame file for the rejecting case.
3. [`verification/Replay.lean`](verification/Replay.lean) embeds the captured frame bytes, not the reference frame. [`verification/lean.log`](verification/lean.log) reports the accepted positive bound and the deficient-input and sign-flip controls. All four Lean declarations depend only on `propext`, `Classical.choice`, and `Quot.sound`.
4. [`execution.json`](execution.json) classifies this execution. [`provenance.json`](provenance.json) binds the local owner revision, Formal checker, runtime, and artifact digests. The owner commit is locally inspectable and is not a release. Numerical recapture requires access to the pinned owner and specified runtime; replay of the retained `Replay.lean` requires the pinned Formal checkout and its tools, not the numerical producer.

The retention check matched the digests of the pre-call packet, the capture record and the numerical payload. It compared all six embedded byte arrays in `Replay.lean` with the corresponding retained inputs, witness, control and return; it also checked the recorded outcomes, budget, exit codes and Lean axiom reports. This review did not rerun the initializer or the proof. `SHA256SUMS` covers the retained files, including the original packet manifest. These checksums identify bytes; they are not a signature by the producer or a claim of scientific acceptance.

Only the pinned pointwise initializer on these two synthetic inputs is covered. The numerical singular-value estimates are diagnostics, not certified values. No production mesh, QE, Wannier90, material data, retries or tolerance changes were involved. The unrecovered historical KSD draft remains a separate provenance gap; this experiment does not reconstruct it.
