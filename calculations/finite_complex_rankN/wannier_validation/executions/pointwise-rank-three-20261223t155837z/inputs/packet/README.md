# Rank-three caller capture and Lean replay packet

**Pre-call only.** The owner/runtime preflight, mock-based software tests and one Lean check on a supplied synthetic payload passed. No real SVD, numerical capture or Lean replay of a numerical return occurred. This packet does not authorize those actions.

## Layout and pins

| Path | Role |
| --- | --- |
| `inputs/` | Outer frame and the two trial matrices. These are the only binary data the capture process reads. |
| `oracle/` | Exact reference and root witness; used by the independent verification process, not the caller. |
| `controls/` | Sign-flipped reference for the independent rejection test. |
| `sources/` | Exact copies of the KSD protocol and fixture, NumPy adapter, capture and replay sources. |
| `checks/` | Software tests and concise local verification receipts. No outputs from the planned numerical run. |
| `plan.json`, `SHA256SUMS` | Pinned plan and packet-wide integrity manifest. |

The parent plan digest is `45aa7766129f4c57f12506edca6269897e9e6775b57466853266945946ae4649`. All six binary artifacts, the adapter, the fixture and the protocol have the same bytes as in that plan. The new plan digest is `c3990d4e034589a4e92f3e2020f37af1c825edab3c11f3b2b1267130c9b43c46`. It binds owner revision `9c124e4bce98e8d5ea3f3d6bb30e184f3f6a1b73`, Formal revision `cab1641f4295c5dfad03cbe69fbc662005311946`, case order, rank floor `1/2` and squared-error budget `2^-80`. No package or campaign changes. Checkouts, caches and temporary outputs stay outside the packet.

## Bridge and checks

`capture_trial.py` checks the runtime and the clean pinned owner checkout before calling anything. It reads only the sealed input matrices and writes the success record's original frame bytes without decoding or converting them. It requires a rank-loss outcome with no frame on the second case. Both inputs are rechecked after each call. An unexpected outcome leaves no complete receipt. A completed future capture would write `returned.bin` and `capture.json` to a fresh scratch run directory outside this packet.

`emit_replay.py` is separate and imports neither the numerical owner nor NumPy. It checks the plan and receipt identities and the digest and size of the return. It embeds the exact return bytes in a Lean file. Lean decodes the embedded bytes, checks the exact-root certificate and applies the frame-error theorem to that candidate. The replay also checks the sign-flip control; the exact rejection of the deficient fixture is separate from the observed numerical rank decision. The emitter's CLI refuses a software-control receipt. It emits source but does not run Lean.

The 17 mock-only tests include capture with both oracle and control directories absent, byte preservation, wrong-result rejection and a tampered-return check. Ruff and strict mypy passed. The pinned runtime preflight passed without invoking the owner. The Lean template passed with warnings as errors on a payload supplied by a software control, not by the numerical initializer. The four Lean results use only `propext`, `Classical.choice` and `Quot.sound`. Ordinary recursion depth was insufficient for the literal byte-array proof; the tested template records a finite depth and heartbeat limit.

## Before any numerical execution

Verify `SHA256SUMS` and the plan digest, and review acceptance settings and authorization for the two calls. Use isolated clean owner/Formal checkouts at the stated revisions and the pinned local Python/NumPy runtime. Set `VECLIB_MAXIMUM_THREADS=1` before importing NumPy. The capture CLI requires explicit opt-in and a new output directory. Preserve the receipt digest from that capture and supply it independently to the emitter; do not regenerate capture to replace a rejected return. Run the generated proof under the pinned Formal checker with warnings as errors, and keep the observed rank outcome and Lean frame-error result distinct.
