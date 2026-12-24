# KSD-owned saved selector returns: bounded kernel replay

Review outcome: `NO_BLOCKING_FINDINGS`. Operator request: `NONE`. This is a read-only consumer replay of KSD's own saved synthetic Stage 2 returns, not a new solve, repository-retention decision, physical/scientific validation, independent expert acceptance or publication. No repository source was edited, staged or committed; dependencies and pins were not changed.

## Inputs and ownership

The execution authority is `/Users/eugene/.local/share/ksdft2effmass/outer-window-numerical-result.qWzh81/`, whose manifest SHA256 is `2a715fb790a3097c7d6efade5ad9b7e93ad4ffb83e574adf4dedc327b7f0ecad`; capture summary SHA256 is `a953a09cb9d744a86cbda881ec302f45d90636d21b976c57e8bfc267ed5dc1e8`. The original input authority is the pre-call packet `/Users/eugene/.local/share/ksdft2effmass/outer-window-capture-readiness.q9GeMR/packet/`, whose manifest SHA256 is `bd4c727b5cd3531940b79407d95610d4716aef52780181863aa06f42be9ca85f` and plan SHA256 is `8ac15af19045f98ef9100e18f7d02fa8da865497ab08accce2ce336b8e55494b`. All 47 manifest-listed files were checked, along with both manifest digests; both case receipts bind the original coefficient files, plan, caller JSON and owner revision. No hash or historical protocol status was refreshed.

The caller input JSON SHA256 is `4ee609a835e710c4f8cb55a8139ec63f6c6e775c4e147c4c69e3cc14cf177693`. Its declared ordered orthonormal ambient coordinates are e1 through e5, identity metric/comparison maps, current window columns 0 through 3 and retained rank 3. Neighbor entries are sparse dyadic real/imaginary numerators over 2, with unlisted entries zero. Weights are exactly 3/4,1/4 for gapped and 1/2,1/2 for tied. The original capturer's exact-dyadic guard and request recipe were inspected read-only; the recipe is not rerun. The projected input words are exact expansions of that JSON/recipe, not additional recorded runtime buffers. The projected file named `backend-operand.bin` is explicitly an ideal recomputation required by the existing untrusted witness emitter, NOT a captured backend intermediate. Its equality to the logical compression is checked, without asserting floating-point intermediate refinement.

The original KSD outputs are `run/gapped.coefficients.bin` (SHA256 `cfed9554e7270770aa7a2bef15105895fd9920ab5e127cc3329bfd8e61faf599`) and `run/tied_cutoff.coefficients.bin` (SHA256 `0ebe8961d8bb27823166f9c59189600b60728172784c064786d292d0f804ea9d`). Each is 192 bytes: 4 by 3, row-major real then imaginary little-endian binary64. Direct readback of emitted logical words reproduces those original files exactly, including signed zeros and column order. The bytes happen to equal the separate Formal engineering run's bytes, but that coincidence is not used to establish KSD provenance. Original KSD paths and receipts are bound independently; no Formal-capture payload is read by the projection.

The capture identifies selector revision `8d0ef5ee92f703685b7093ac5feee654a5be5711`, tree `61514598de078081d1dc3f91e842f1237244a09c`. Its detached readiness clone was found at `../scratch/owner` and checked clean at that identity. Existing capture metadata records Python 3.14.6 / NumPy 2.5.1, one call per case. This replay invokes neither Python selector nor NumPy nor an eigensolver; it does not newly attest producer authenticity or execution-environment observations.

## Exact acceptance correspondence

The historical fixture (SHA256 `10925dfe6b58e9b1482bfc8463dffee5c46080fab89575a952aae86c12dd8852`) fixes three separate dimensionless tolerances, each norm or absolute error at most $2^{-36}$. The caller's rounded coefficient columns are $\widehat C$, the exact compression is $Z$, and the gapped reference is $Q_*=B^\dagger N_u B$ in the four-coordinate window basis.

| Case | Gram norm $\|\widehat C^\dagger\widehat C-I\|_F$ | Absolute raw-score error $|\operatorname{Re}\operatorname{tr}(\widehat C^\dagger Z\widehat C)-s_*|$ | Raw product norm $\|\widehat C\widehat C^\dagger-Q_*\|_F$ |
| --- | --- | --- | --- |
| Gapped | Pass, $\le 2^{-36}$, nonzero | Pass, $\le 2^{-36}$ | Pass, $\le 2^{-36}$, nonzero |
| Tied cutoff | Pass, exactly zero | Pass, exactly zero | Not applicable; no reference projector prescribed |

The gapped Gram-power and raw-product-power both equal `202063538470986548067739141009 / 6427752177035961102167848369364650410088811975131171341205504`. Its exact raw trace score is `26620662604792816082886423867387 / 10141204801825835211973625643008`, with absolute error `1348544343445509 / 10141204801825835211973625643008`. Tied raw score is exactly 9/4. These rational metric identities are freshly kernel checked against KSD's sealed report values, not merely compared by Python.

Formal's generic checker charges a combined score budget $|\widehat s-L|+(U-L)$, which is not automatically identical to KSD's absolute raw-score criterion. Here the replay separately proves $L=U=s_*$, with $s_*=21/8$ or $9/4$, before deriving each separate absolute-score statement. It separately proves a norm inequality for the actual raw product $\widehat C\widehat C^\dagger$, not for the auxiliary exact range projector $P$. The squared Gram budget $2^{-72}$ is converted to the norm bound $2^{-36}$ by a real-arithmetic client lemma. Thus no KSD threshold or metric is silently replaced by the generic certificate policy.

The checker additionally establishes exact rank, trace and range for $P$ using $W\widehat C=I$, $\widehat C W=P$ and Hermiticity. The gapped $P$ equals the reference, but the raw rounded Gram and raw frame product are not asserted equal to ideal identities/projectors. At the tie a genuinely different synthetic optimal range also accepts. Invalid words, a forged inverse, a zero gapped Gram budget and a feasible suboptimal range reject. Those controls are synthetic clients, not additional numerical calls or replacement KSD payloads.

```mermaid
flowchart TD
  K[Original KSD plan, caller JSON and 192-byte returns] --> W[Exact word projection and byte readback]
  W --> C[Existing FrozenSelection checker and soundness]
  C --> R[Exact selected-range projector and dual bounds]
  C --> G[Raw Gram bound]
  R --> S[Prove L equals U equals fixed oracle score]
  S --> A[KSD separate absolute raw-score bound]
  W --> P[Gapped raw C C-adjoint reference error]
  G --> F[Both cases meet unchanged applicable fixture thresholds]
  A --> F
  P --> F
```

## Checked source identity and validation

Formal is dirty `main` at `67450dc36f6e1f6635a177624056456e4bb89a09`; HEAD alone does not contain or reconstruct the checker. The inventory in `owned-Lean-inventory.json` identifies all 269 owned Lean files. The aggregate SHA256 is `5e8687d131cf75e9390baf54103a6131a4890e699b068ba543b78f2067d2aecb`, computed from sorted UTF-8 `path + NUL + file-SHA256 + newline`. The checker file SHA256 is `48db0d2863bb62f403fd1a3f7ce9f69fd533e3e0a1a9156f7c35fc1f4a53f39d`. The exact 97-file dirty Formal baseline and toolchain/pin hashes are recorded in `baseline.json` and rechecked at closeout. No new source tree, immutable commit or release is claimed.

Lean 4.36.0, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, and Lake 5.0.0-src+611c117 were inventoried. The strict checker-leaf build passed 6,425 jobs. Pin inspection confirms all 12 resolved revisions are immutable commits. Final client replay passes warnings-as-errors with 22 named reports, each using only `propext`, `Classical.choice` and `Quot.sound`. The development replay first exposed two unused `<;>` linter diagnostics; the private client uses the suggested `;` spelling, with no linter suppression, heartbeat increase or mathematical change. No full repository build/audit, full Python suite or document rendering is newly claimed: repository source is unchanged and the existing source-bound AUD-VAL-239 evidence remains separate.

```bash
LEAN_NUM_THREADS=1 lake --no-cache --wfail build ProjectKoios.Numerics.Certificates.FrozenSelection
LEAN_NUM_THREADS=1 lake env lean -j 1 -DwarningAsError=true /private/tmp/koios-ksd-selector-replay.gfsTdS/ReplayKSD.lean
PYTHONDONTWRITEBYTECODE=1 /Users/eugene/repos/projectkoios/.venv/bin/python -B scripts/check-pins.py
```

`logical-word-projection/` contains derived scratch data only; `replay/Replay.lean` is the unchanged emitter's base client, and `ReplayKSD.lean` adds the consumer-specific claims in namespace `KSDSelectorConsumer`. These are private engineering artifacts, not a second capture authority, package API, canonical manifest addition or retained KSD result. Auxiliary proposal generation is untrusted; closed equations and bounds are kernel checked. The byte-to-word and source/provenance associations are independently read back outside Lean, not a proved general filesystem/runtime refinement.

## Review dispositions

| Concern | Disposition | Evidence / next action |
| --- | --- | --- |
| Formal run substituted for KSD execution | `NO_ACTION_REQUIRED` | Original KSD receipts and files bind independently; both direct original-byte readbacks pass. |
| Generic combined score silently replaces KSD metric | `NO_ACTION_REQUIRED` | Two fresh oracle-enclosure claims plus separate absolute-score claims establish the instance correspondence. |
| Exact $P$ substituted for rounded raw frame product | `NO_ACTION_REQUIRED` | Separate raw-product power and real norm claims use $\widehat C\widehat C^\dagger-Q_*$ directly. |
| Tied projector wrongly compared to one oracle | `NO_ACTION_REQUIRED` | Not applicable by original policy; no tied reference comparison added. Distinct optimal synthetic ranges accept. |
| General backend, producer authenticity and physical basis identity | `SAFE_TO_DEFER` | Outside this instance-level synthetic replay; revisit before general numerical-refinement or physical claims. |
| Formal source uncommitted; KSD run outside Git | `SAFE_TO_DEFER` | Exact inventories and artifact hashes identify this replay. A separately authorized reviewed source commit and retained evidence decision are needed before durable integration/publication. |

No operator input is required to complete this bounded replay. No new solves, captures, owner writes, source edits, staging, commits, pin/dependency changes, installations, cleanup, repository retention, scientific validation or publication occurred. Coordinate/basis semantics remain the authored fixture's declared semantics, not authentication of an actual material window. Existing execution README and protocol histories remain untouched.
