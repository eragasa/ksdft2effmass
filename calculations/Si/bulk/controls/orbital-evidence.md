# What does the second silicon s trial identify?

The historical construction specifies a **trial function**, not the identity of
an optimized orbital. Two different questions follow. B3 asks what observations
would support an interpretation of $s^*$. B4 asks where the actual ten-trial
alignment loses rank and whether the retained evidence explains that loss by
symmetry. The first question cannot settle the second.

## B3 — tests that distinguish the interpretations

The [S1 ultrasoft pseudopotential inventory](../protocol/decisions/atom-to-bulk-operator-reduction.md)
gives one `3S` and one `3P` radial function in `PP_PSWFC`: four spatial candidates
per site, not five. `PP_BETA` projectors do not supply more orbitals. In contrast,
the [Wannier90 trial specification](../protocol/input-records/source-associations.md)
uses four hybrids per site and two additional columns, 9 and 10, one per site.
`Si:l=0:r=2` specifies a one-node radial trial, not a principal quantum number.
Neither the UPF count nor the node identifies a silicon $4s$ state.

These are **proposed tests**, not three mutually exclusive assignments. Before
using material data, freeze the reference, comparison subspaces, allowed changes
of frame, held-out cases, tolerances and uncertainty budget. A missing comparison
map or unresolved margin makes a test inconclusive, not negative.

### Atomic character

For the same verified S1 file, specify a separate atomic reference: charge,
configuration, spin, radial normalization, boundary conditions and continuum
threshold. Distinguish a bound excited one-electron solution from a box state by
checking energy and radial-tail stability as the boundary recedes. A generating
configuration or a positive-energy scattering solution is not that bound state.
An orbital energy difference is not a measured excitation energy.

Embed the trial and reference in the same declared space with positive metric
$S$. To test **additional** character beyond a normalized valence $s$ reference
$v$, remove $vv^\dagger S$ from the identity and apply the resulting projector to
both candidates. Call the residuals $a$ and $b$. Require resolved nonzero norms
before comparing the dimensionless squared overlap

$$
\frac{|a^\dagger S b|^2}{(a^\dagger S a)(b^\dagger S b)}.
$$

A resolved mismatch rejects this particular correspondence. Even a match tests
the trial only. Attribution to a bulk orbital needs a separate embedding and
overlap with an independently identified bulk subspace. Qualify a different
pseudopotential separately; do not mix references.

### Crystal localization

Ask whether a **pair of additional site-centered directions** persists in a
specified crystal construction. Independently identify the base subspace and
measure what remains of the proposed pair after projection off it. Require rank
two, then compare the pair's projectors or principal angles in a common parent
space across independent initializations. Record centers modulo translations,
spreads, real-space tails and site-symmetry action in the declared localization
convention. Check reciprocal sewing and neighboring frames, not just one point.

Rotating two equivalent $s$-like functions can change their individual overlaps
without changing their span. If the pair is stable but the site assignment is
not, report only the pair. Resolved drift beyond the prescribed locality or
subspace limits rejects the specified stability claim. Neither localization nor
an initial center proves atomic ancestry. S110 supplies no accepted ten-orbital
map for this test.

### Effective auxiliary coordinates

Fix an independently justified eight-dimensional comparison space. For a
Hermitian eight-plus-two model in orthonormal coordinates, let $H_8,H_2$ be the
diagonal blocks and $K$ the upper-right coupling, all in eV. At fixed momentum
and real $E$ in the same energy reference, outside the spectrum of $H_2$, test

$$
\Sigma(E)=K(EI_2-H_2)^{-1}K^\dagger,\qquad H_{\rm eff}(E)=H_8+\Sigma(E).
$$

Compare the predicted correction with an **independent** eliminated-space
response at held-out energies and momenta. Compare also with deletion ($H_8$)
and a fixed static correction. Resolve distances to poles before inversion.
A third singular value of the required correction above the full error budget
rules out this two-coordinate correction for that fixed $H_8$. Rank at most two
is only necessary: the same blocks must predict the energy dependence. Replacing
$(K,H_2)$ by $(KV,V^\dagger H_2V)$ for unitary $V$ leaves $\Sigma$ unchanged.
Even a predictive correction cannot identify unique atomic orbitals. The
[B2 synthetic check](../../../../python/tests/ksdft2effmass/model_systems/slater_koster/model/test__DiamondSp3sStarModel__hamiltonian_at__auxiliary_orbital_elimination.py)
checks elimination within one model, not this independent comparison.

## B4 — where the historical alignment fails

Use the [adopted S30 association](../protocol/decisions/s30-state-identification.md)
on the 216 C6 construction indices only. In the scalar, non-SOC 20-band parent,
$C=AT^\dagger$ converts the AMN hybrids to the two site-ordered trial blocks;
$W=U_{\rm dis}U$ denotes the retained frame in the corresponding parent order.
AMN already includes the ultrasoft metric. The dimensionless raw overlap is
$B=W^\dagger C$, not an overlap of whitened trials. The
[producer](../reduction/common-space/rank-diagnosis/executions/csd1-run-001/result.json)
and [independent correlation](../reduction/common-space/independent-verification/executions/csd1v-run-002/producer-correlation.json)
leave **214 rank-ten and two rank-nine points** at the unchanged raw threshold
`5.890206739032098e-7`. These are resolved ranks, not exact nullities.

Let $P$ project onto the historical outer window, $[-6,21]$ eV in the native
S30 reference. The [20-band trials](../reduction/common-space/window-diagnostics/results/trial-subspace-diagnostic.json)
are independent everywhere. The next two restrictions have different effects:

| Construction index | $PC$ in bands 1–14 (one-based) | Actual $B$, nominal minimum singular value |
|---|---|---:|
| 0 (Γ) | upper bound ≈ `1.12434e-11` on the minimum | `5.36102e-13` |
| 12 (grid label `(0,1/3,0)`) | lower bound ≈ `0.0220838` on the minimum | `2.01866e-7` |

The bounds are displays under the [window diagnostics' input assumptions](../reduction/common-space/window-diagnostics/findings.md),
not solver error bars. At [Γ](../reduction/common-space/window-diagnostics/results/gamma-window.json),
any orthonormal frame inside the window satisfies
$W^\dagger C=W^\dagger PC$, hence $\sigma_{\min}(B)\leq\sigma_{\min}(PC)$.
Changing the retained frame within that window cannot rescue the gate. The
[excluded response](../reduction/common-space/window-diagnostics/results/gamma-excluded-bands.json)
is concentrated in band 15, not an identified atomic orbital.

At index 12, the [cap preflight](../reduction/common-space/window-diagnostics/results/window-feasibility.json)
raises only the upper edge; `points[12].newly_admitted_bands_one_based` is empty.
Thus its bands 1–14 and trial lower bound also apply to the **original** window
at that index. The window preserves all ten directions; the small overlap appears
when comparing with the particular retained space. A unitary rotation within
that space leaves the singular values unchanged. The positive
[whitened minimum lower bound](../reduction/common-space/window-diagnostics/results/trial-whitening.json)
at 12 does not replace the raw test. No localization defect or new window choice
follows.

The [independent result](../reduction/common-space/independent-verification/executions/csd1v-run-002/independent-verification.json)
records `group_weight_intervals_s_p_s_star` for each isolated minimum direction.
At **both** points the exact endpoints put the combined $s^*$ weight between
0.80 and 0.81 and the $s$ weight between 0.19 and 0.20. These are squared trial
coefficients, not populations. The smaller $p$ contributions actually separate:
the upper endpoint at Γ is below `0.0008`, while the lower endpoint at 12 is
above `0.001`. These inequalities use the stored rational endpoints in the
specified trial basis. They do not assign symmetry sectors.

## CSD2 evidence boundary and human decision

**Retained-record assessment: `INSUFFICIENT_RETAINED_SYMMETRY_DATA`.** This is
an assessment of the reviewed bundle, not a new execution or a change to the
producer's `CSD2: not-run` record. The [index inventory](../reduction/common-space/rank-diagnosis/executions/csd1-run-001/point-inventory.json)
gives candidate operations by `point_permutation[j] == j`:

| Index | Geometric stabilizer operation IDs | Geometric star |
|---|---|---|
| 0 | 0–47 | `{0}` |
| 12 | 7, 12, 23, 28, 34, 42 | `{2,4,12,24,72,86,144,172}` |

Only 12 fails in its star. At **all eight** indices the cap preflight reports
bands 1–14, no additions and a displayed trial minimum lower bound above `0.02208`.
Thus different outer-window band counts cannot explain this pattern. The stars
are integer-grid relations modulo six, not proof of exact equality between
transformed native wavevectors or evidence of physical symmetry breaking.

The [source declaration](../protocol/input-records/source-state-assertions.json)
binds AMN, U and U_dis. They give overlaps and frames, not the electronic action
of a spatial operation. The [converter outputs](../simulations/evidence/sssp-1.3.0-pbe-efficiency-qe-7.5-accepted-s1-pw2wannier90-c6-b20-w21-aiida-precise/result/artifact-manifest.json)
include energies and neighbor overlaps, not authenticated symmetry matrices.
The [parent manifest](../simulations/evidence/sssp-1.3.0-pbe-efficiency-qe-7.5-accepted-s1-pw2wannier90-c6-b20-w21-aiida-precise/result/parent-saved-state-manifest.json)
identifies wavefunction files. That is not a reconstruction of their action;
this assessment does not rule out a separately reviewed reconstruction.

For each actual little-group operation $g$, a diagnosis would need the parent
action in the same band gauge, with reciprocal shifts, fractional translations,
phases and metric fixed. Check closure of both subspaces and authenticate their
actions $D_C,D_W$ independently of $B$. Bound leakage, representation-law and
$D_W(g)^\dagger B D_C(g)-B$ residuals. Only then compare sector dimensions and
rank using projectors checked for idempotence, orthogonality and completeness.
The reviewed records do not supply these checks. Neither a sector mismatch nor
its absence is established.

**Stop:** `blocked-orbital-alignment-rank-deficient-no-fit`. No pseudoinverse,
dropped direction, reduced-rank fit or spectral result repairs S110. Under the
[controlling protocol](../research-protocol/controlled-reduction-protocol-hopping-first.tex),
CSD3 belongs to the scientific owner: retain the stop or choose at most one
successor question (spectral only, fixed global unitary, separately projected
rank nine, or a new atomic-semantic source). Record the question, source, state
space, basis, gauge, energy reference, units, geometry, forbidden fallbacks and
stop/continue criteria. No choice is made here. HF0–HF4 and separate execution
authorization still precede activation.
