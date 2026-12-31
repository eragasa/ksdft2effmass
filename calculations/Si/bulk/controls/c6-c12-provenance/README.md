# D1 — silicon C6/C12 provenance and evidence assessment

**The historical spectral comparison is reproducible from the identified files.
It is not a convergence study or an accepted reduction.** On the 216 common
construction points, the two ten-band spectra differ by 0.048209 eV RMS. On
the interpolated path the difference is 0.083100 eV RMS. The C12 two-shell
model has a smaller validation RMS than the C12 first-shell model, yet gives a
negative candidate gap. These are two separate observations: the construction
changes the target, and a smaller spectral residual need not preserve its gap.

This [D1](../../development-plan.md) dossier records a read-only reconstruction
and the limits of the historical records. It does not import the C12 branch,
admit evidence, supersede the [hopping-first protocol](../../research-protocol/controlled-reduction-protocol-hopping-first.tex)
or authorize a new analysis, calculator run, fit, rendering or publication.

## Which bytes support the comparison?

The [identity crosswalk](identities.json) names KSD donor
`b0af45f4eea97ee41eb0e2ae23a35a986a6c6e78` and audit base
`b3a4af14739aab7bc0e36908c9b7c38567b8bf24`. Use the commit, not a checkout
name or a current implementation. The donor need not be reachable from the
audit base. If an object is unavailable, its digest is a reference, not a copy.

- `structure` and `analysis_sha256` name donor files relative to `bulk_root`.
  In `parent` and each mesh's `stages`, append each `sha256` key to its
  `donor_directory` under that root. Verify raw Git blob bytes, not parsed or
  reformatted records. For C6 the listed stage files also match the audit base;
  localization now lives at [run-001](../../simulations/evidence/wannier-localization/run-001/).
- `feasibility_ksd_sha256` uses KSD repository-relative donor paths. For each
  mesh `parser_sha256` uses paths in `projectkoios-simulations` at that mesh's
  `feasibility_simulations_commit`. The six parser files match the recorded
  revisions, `57f1c811e8238e908048885017f9dc85ac9e7cdf` for C6 and
  `ec670681466f3ce0cc58db589d45c13a011f9b10` for C12. These are feasibility
  source bindings, not proof of runtime imports or calculator build identities.
- A `native` entry binds one stage's **occurrence**, `relative_path`, byte
  count and SHA-256. The SCF inventory uses `path` instead of `relative_path`.
  The historical absolute strings remain in their original records. Do not
  copy them into new locators or resolve an arbitrary path from a manifest.

Both branches use the same [S1 parent](../../simulations/evidence/sssp-1.3.0-pbe-efficiency-qe-7.5-accepted-s1-parent-scf-gamma-k10-c42/result/scf-saved-state-manifest.json)
(Γ-origin SCF K10, 42/336 Ry, historical scalar PBE ultrasoft potential).
This is not the [provisional C48/K8 case](../../provisional-use-disposition.md)
or qualification of another pseudopotential. Each branch records four stages:

1. QE 7.5 NSCF on a Γ-origin mesh, with 20 bands. The parent manifest and
   UPF identities agree across branches.
2. Wannier90 3.1.0 preprocessing. The retained NNKP matches the converter copy.
3. `pw2wannier90.x` conversion. Its parent manifest matches that branch's NSCF
   saved-state manifest. The AMN, MMN and EIG inventory entries agree with the
   localization inputs.
4. Ten-function localization with outer window `[-6, 21]` eV and frozen window
   `[-5.85, 8]` eV. Use the localization WOUT, not the preprocessing WOUT.

Each campaign records one invocation, zero retries and an execution record
with return code zero. The historical record check matched 116 retained
input/output copies to inventory sizes and hashes (17, 13, 13 and 15 per
branch). This associates the records; it does not attest to every historical
process or reauthenticate every saved-state payload.

### Read-only input rule

For authorized access only, use the [pinned migration](../../protocol/path-migrations/native-storage-001/)
and [resolver](../../common_space/native_storage.py). For each declared stage,
require the inventory root to equal `storage.historical_root / occurrence`,
where `storage = SiliconNativeStorageMigration.retained()`. Check the exact
inventory entry against the crosswalk and source binding. Resolve
`storage.locate(storage.historical_root / occurrence / relative_path)`;
require the exact canonical regular file, no symlink or fallback. Verify size
and SHA-256 **before decoding the same bytes**. Stop on absence, substitution,
ambiguity or change. Location alone never authenticates content.

The two converter `result/silicon.eig` names in the old analyses are ignored
by Git. D1 authenticated the declared converter `run/silicon.eig` on each
mesh against both analyses and the inventories, not a search result. The
other external reads were localization `run/silicon_u.mat`,
`run/silicon_u_dis.mat`, `run/silicon_hr.dat` and `run/silicon_wsvec.dat`.
These ten distinct files total 41,812,622 bytes; file identities, sizes and
modification/change timestamps were unchanged at completion. For the trajectory
check D1 used the two tracked `result/silicon.wout` blobs verified against the
localization inventories and figure data. No external payload is included here.

## How the reconstruction was checked

This was an independent implementation of the numerical steps, **not** an
independent calculation or a blind confirmation. The historical outputs were
already known. The audit used the design, source identities, recorded candidate
coordinates and selected parameters; it did not run donor scripts, use stored
spectra as inputs, repeat optimization or choose new points from residuals.
Neither the revealed 408 parent values nor the unopened 402 confirmation
geometry or values entered the reconstruction. The former remain evaluation-only.

Use the nominal [right-handed S1 cell](../../simulations/structures/Si.PrimitiveUnitCell.RightHanded.RelaxedS1.json),
with lattice parameter 5.469182093640207 Å, direct columns $A$ and reciprocal
columns $B=2\pi A^{-\mathsf T}$ in Å$^{-1}$. This does not identify nominal
and executed QE coordinates as numerically identical; see the [source
associations](../../protocol/input-records/source-associations.md) and [S30
decision](../../protocol/decisions/s30-state-identification.md). Use ascending
zero-based band indices and the unchanged native EIG reference in eV.

### Two representations within each mesh

Read EIG by one-based point and band labels, requiring all 20 entries exactly
once at each point. Read the complex gauge matrices with the first index
varying fastest. The two printed point lists coincided; the largest component
difference from the ordered rational grid was $3.34\times10^{-11}$ or less.
Use those printed coordinates for the construction check. With $D=U_{\rm dis}$
($20\times10$) and unitary-gauge file $U$ ($10\times10$), form

$$
H_{\rm con}(q)=U^\dagger\bigl[D^\dagger\operatorname{diag}(E(q))D\bigr]U.
$$

This separates subspace selection from the basis change. Do not reorthogonalize
printed matrices. Independently join HR and WS-vector records by $(R,i,j)$.
For each native degeneracy $d_R$ and list of $m_{Rij}$ shifts $T$, accumulate

$$
C_{ij}(R+T)\mathrel{+}=\frac{H^{\rm file}_{ij}(R)}{d_R m_{Rij}},\qquad
H_{\rm HR}(q)=\sum_L C(L)\exp(2\pi i q\cdot L).
$$

Require complete pairing, positive counts, distinct shifts in the construction
superlattice and $\sum_R 1/d_R=N^3$ for mesh edge $N$. Both expanded lists
closed under reversal with zero measured pair defect. Direct phase products
and a positive-sign, unnormalized inverse FFT after addition modulo $N$ agreed
within $5.69\times10^{-14}$ eV per entry on the exact rational grids. This
checks two evaluations of the same coefficients. Check Hermiticity before
using the upper triangle for eigenvalues. Subtract matrices only **within**
each branch in native Wannier order; never identify the two Wannier gauges.

| Construction check | C6 | C12 |
|---|---:|---:|
| Points | 216 | 1,728 |
| Native → expanded translations | 279 → 383 | 1,957 → 2,191 |
| Largest absolute matrix-entry difference (eV) | 2.15585e-5 | 6.55574e-5 |
| Largest per-point Frobenius difference (eV) | 7.38406e-5 | 1.99482e-4 |
| Largest absolute ordered-level difference (eV) | 2.89317e-5 | 6.67759e-5 |
| Recorded entry bound (eV, rounded) | 1.52838e-4 | 1.22199e-3 |
| Recorded Frobenius and spectrum bound (eV, rounded) | 1.52745e-3 | 1.22189e-2 |

All three discrepancies exceed the old fixed diagnostics (respectively
`2e-5`, `5e-5`, `2e-5` eV) and lie inside the recorded format-aware bounds.
The [initial C6 failure and correction](../../analysis/c6-b20-w21-untruncated-characterization/README.md)
remain distinct. Six HR decimals alone give a worst-case entry contribution
$\sqrt{2}\,(0.5\times10^{-6})\sum_R 1/d_R$ eV; the records also propagate
gauge and EIG rounding. These are representation checks, not estimates of
mesh or parent error. Separately, comparing the lowest construction levels
in order with parent EIG levels at or below 8 eV (the historical upper-cut
check) gave maxima below $1.32\times10^{-9}$ eV over 954 and 7,648 levels.
This does not test eigenvector identity.

### Between meshes: signed spectra, not operator differences

For $0\le i,j,k<6$, pair index $36i+6j+k$ with $144(2i)+12(2j)+2k$.
Compare $H_{\rm con}$ eigenvalues there. For the path use $H_{\rm HR}$ at
200 equal intervals per leg on L–Γ–X–K–Γ, counting each junction once:
$(1/2,1/2,1/2)\to\Gamma\to(1/2,0,1/2)\to(3/8,-3/8,0)\to\Gamma$.
Do not track branches through crossings or recenter either source. Pool the
ten ordered differences per point with equal weight; take the linear sample
percentile of their absolute values.

| C12 minus C6 (eV) | Points | RMS | Absolute 95th percentile | Absolute maximum |
|---|---:|---:|---:|---:|
| Shared construction | 216 | 0.04820919 | 0.09795735 | 0.33708623 |
| Interpolated path | 801 | 0.08309979 | 0.18926562 | 0.51080759 |

The largest discrepancy from the historical **signed difference arrays** was
$3.56\times10^{-14}$ eV and $3.91\times10^{-14}$ eV respectively. These are
reconstruction discrepancies, not the differences between the sources.
Two meshes do not establish convergence or isolate the effect of mesh density
from changes in the selected subspace and localization.

### The two Γ references and locality

At the six recorded signed Δ candidates per mesh, reevaluate HR band 4. From
its lowest sampled value subtract either HR band 3 evaluated separately at Γ
(comparison) or construction band 3 there (spectral feasibility). The latter
uses two representations **within one mesh**, not a different energy zero. Neither calculation certifies a global extremum.

| Quantity (eV) | C6 | C12 |
|---|---:|---:|
| HR Γ band 3 | 5.983131647 | 5.983157586 |
| Construction Γ band 3 | 5.983119128 | 5.983119129 |
| Candidate gap, HR Γ | 0.689244745 | 0.611435464 |
| Candidate gap, construction Γ | 0.689257263 | 0.611473921 |

The HR gap changes by −0.077809281 eV. The within-mesh gap offsets are
12.518 and 38.457 µeV, much larger than last-bit changes from batching Γ.
D1 also reevaluated the 19-point Cartesian Hessian at each recorded center
for steps 0.001, 0.002, 0.005 and 0.010 Å$^{-1}$, converting offsets by
$B^{-1}$. Across 48 stencils the maximum absolute differences from the stored
principal curvatures and mass ratios were $3.64\times10^{-8}$ eV Å² and
$4.48\times10^{-8}$ respectively (rounded up). These are source-relative
finite differences, not a new valley search or validated silicon masses.

For each source separately, group translations by $\|AL\|$ rounded to nine
decimals in Å. Sum included coefficients modulo 21 before each inverse FFT.
Compare the resulting ordered levels with that source's full support on the
Γ-origin $21^3$ grid. Use all bands, band 4, and band 4 within 0.5 eV of its
full-grid minimum (654 C6 and 556 C12 points). Across 18 and 59 shells, the
RMS, maximum and absolute 95th percentile, omitted Frobenius tail and sum of
omitted spectral norms matched the retained summaries within $4.80\times10^{-14}$
eV. The shell powers matched within $8.89\times10^{-16}$ eV². The support is
gauge-dependent. These diagnostics do not replace the S105 full-support choice.

## Fixed models, not a new fit

Use the 15 named eV parameters from each selected model, checking the saved
order and seven zero second-shell entries for M1. The three historical KSD
source files differ from the audit-base geometry, model and parameter modules. D1
used the audit-base `DiamondSp3sStarModel.cell_gauge_model` and PhysKit
`DenseBlockHoppingBlochEvaluator`, including onsite terms. The ordinary-cell
and full-center matrices are related by a diagonal unitary at fixed momentum;
only their eigenvalues were needed. This is not an alignment to Wannier orbitals.

For zero-based mesh triples with sum $s$, role zero is fit and one is validation:
$s\bmod 2$ on C6 and $\lfloor(s\bmod 4)/2\rfloor$ on C12. Doubling the triple
preserves the role. Both partitions are exhaustive and disjoint (108/108 and
864/864). Compare model minus construction eigenvalues without a shift. For
gaps use each model's own Γ band 3 and lowest band 4 among its recorded
candidate locations. The final column counts **historical label flags**, not
independently identified valleys.

| Mesh | Model | Fit RMS (eV) | Validation RMS (eV) | Candidate gap (eV) | Δ flags true |
|---|---|---:|---:|---:|---:|
| C6 | M1 | 0.845155 | 0.777484 | 0.302213 | 0/6 |
| C6 | M2 | 0.769843 | 0.749190 | 0.037472 | 1/6 |
| C12 | M1 | 0.760106 | 0.765717 | 0.486900 | 1/6 |
| C12 | M2 | 0.689416 | 0.696678 | −0.372024 | 6/6 |

All overall and per-band RMS and maximum residual summaries agreed within
$1.60\times10^{-14}$ eV; all 34,560 C12 F06 residual entries agreed within
$4.27\times10^{-14}$ eV. The 36 start records are historical, not rerun.
Keep the initial C6 invalid-label comparison and subsequent disposition
correction separate. A failed family match precludes a six-valley position or
mass comparison, even when an end-observable gap is available. C12 M2 retains
the six flags but misses the construction-reference candidate gap by −0.983498
eV. This neither accepts M1 nor proves that no better parameter vector exists.
The validation roles are historical development roles, not fresh confirmation.

## Evidence and publication decisions still open

| Material | What D1 establishes | What is still needed |
|---|---|---|
| Occurrences and native data | Record associations and selected byte identities | Preserve access to exact objects and migrated inputs. Review redistribution separately for native data, UPF, third-party material and derived outputs. |
| Numerical summaries | Descriptive reconstruction suitable for consideration in a methods discussion | Review the reconstruction and retention plan before admitting or citing results. No new parent fidelity, operator equivalence or scientific acceptance follows. |
| Historical analysis authority | The recommendation's `authorization-boundary.json` covers preparation only | Establish any separate authority for comparison, fitting and rendering. Consumed calculator grants and this audit do not confer publication rights. |
| Figure revisions | All six current SVG, PNG and plot-data triples match their manifest | Resolve or explicitly exclude the initial SVG identities, check rights including fonts, and review a separately versioned rendering against the original contract. |

The WOUT display columns match F01/F02 exactly: DIS iterations 1–1517 and
1–4629; CONV iterations 0–378 and 0–964 for C6 and C12. Printed values do not
recover unrounded stopping histories. The initial PNG and plot-data records
resolve, including the separately named initial F05 files. **None of the six
initial SVG digests matches the corresponding retained bytes**, including the
initial F05 SVG. The cause is unknown. Preserve the failed rendering record,
the original manifest, the axis correction and the current manifest separately.
Do not overwrite hashes or treat presentation floors as nonzero measurements.

The retained renderer and the frozen `figure-contract.json` differ:

- F01/F02 show the thresholds but do not annotate the three- and six-iteration
  windows. F02 **does** show a “final 20%” inset. Its change panel starts at
  iteration 1 although the data retain iteration 0. The lines also need
  non-color distinctions.
- F03 sets symmetric limits from the shared-point differences alone and
  autoscales the path panel. It does not use one symmetric difference scale.
- F05 draws shell power with connected markers rather than steps and shows
  all-band RMS without the required conduction-edge RMS. Report display floors
  separately from stored values. At full support the tails are zero, but the
  all-band RMS residuals (C6: 5.31e-15 eV; C12: 8.45e-15 eV) are nonzero and
  below the 1e-14 eV display floor. The final shell powers are also nonzero.
- F06 labels model gaps and family status rather than gap **discrepancies**.
  The failed M1 family needs an explicit undefined same-valley comparison.

No figure was rendered in D1.

The original [S110 rank failure and CSD2 evidence limit](../orbital-evidence.md)
remain binding. The comparison neither selects CSD3 nor opens dependent stages.

### Audit trace

The local check used CPython 3.14.6 on arm64, NumPy 2.5.1, SciPy 1.18.1 and
the audit-base [locked](../../../../../python/uv.lock) PhysKit and Optimization
revisions. Binary64 comparisons to retained energy summaries used an absolute
`1e-10` eV software check; stencil comparisons used `1e-6` in the reported
units. These checks are separate from native serialization bounds and from
scientific criteria. The following SHA-256 identities distinguish the one-off
local checks from maintained software. The scripts and log are not distributed
by this dossier; the method above describes how to repeat the checks with
separately authorized access.

| Local artifact | SHA-256 |
|---|---|
| `sources.py` | `8d5bc631e05e92265a7fe205013930798ef6ba2eccc9c08dc4e1266d8a609996` |
| `reconstruct.py` | `441db64b7078e8bacba86209aa8703a15b4f2cdfb9694a4550b6d14185afe2aa` |
| `final.log` | `6c93ce60f4a00445aa23c823d74a026b1307ef16afa89451a49c15ee29c408a6` |
| `ledger.py` | `20990e67624f0815c6ad7a3a43e32fbdb163b8237dd9458548788533f94ca54d` |
