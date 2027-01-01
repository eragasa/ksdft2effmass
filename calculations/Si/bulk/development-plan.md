# Bulk-silicon calculation development plan

## Objective

Construct and qualify one scalar-relativistic, non-spin-polarized, non-SOC bulk-silicon
parent; build a compatible ten-spatial-orbital Wannier representation; and determine
whether a frozen finite hierarchy contains a common witness satisfying both spectral
and aligned-operator tolerances.

Every conclusion is bounded by the declared pseudopotential, exchange--correlation
approximation, geometry, meshes, retained manifold, alignment family, candidate
inventory, and verification tolerances.

## Stage 0 — close the audited-bootstrap disposition

Inputs:

- the retained direct-results audit;
- the finite-setting analysis and decision packet;
- the setting-disposition record; and
- the IEEE-warning investigations.

Completed decisions and diagnoses:

1. C48/K8 (48/192 Ry and a shifted $8\times8\times8$ mesh) was selected as a
   provisional finite-setting parameter pair;
2. the first instrumented trap was localized to external OpenCL discovery during
   startup; and
3. a separate cross-BLAS, cross-MPI `ZHEGVX` operation during initial-wavefunction
   subspace diagonalization was classified as IEEE divide-by-zero.

Remaining production-acceptance gates:

1. compare C48/K8 observables and residuals through an independently identified
   established QE/toolchain path;
2. retain or further classify the invalid, overflow, and underflow flags according to
   the comparator evidence;
3. freeze the exact mixed cutoff--mesh interaction corner implied by C48/K8; and
4. authorize every bounded successor execution separately.

These items do not block explicitly labelled downstream development or exploratory
analysis under the [provisional-use disposition](provisional-use-disposition.md). They
do block production-parent and publication-grade acceptance. The provisional selection
is not an infinite-setting result.

## Stage 1 — freeze the seed-bound numerical-qualification contract

Before the first successor execution, bind:

- the selected 692-byte `Si.PrimitiveUnitCell.RightHanded` seed \(S_0\), SHA-256
  `7bef37dfe20ce58a137de942ec1fa0aa50d6e7049b0265790f12171bc834529a`, explicitly
  labelled as a qualification geometry rather than an accepted production lattice;
- the intended physical branch;
- exact Quantum ESPRESSO executable and input identities;
- exact pseudopotential content identity and redistribution boundary;
- exchange--correlation approximation, occupations, solver policy, and warning policy;
- a prospectively declared coupled wavefunction/charge-density cutoff inventory;
- a prospectively declared k-point inventory, offset, symmetry policy, and mixed-corner
  checks;
- observables, selection rules, extension budget, retry/stop policy, and expected
  compact and external native artifacts; and
- separate bounded execution authorization for every admitted occurrence.

A failed identity or authority gate stops the calculation. No result on \(S_0\) is a
transferable cutoff or k-point certificate for another structure.

## Stage 2 — qualify settings, then structure, then confirm the pair

The execution order is fixed:

1. **Cutoff and k-point qualification on \(S_0\).** Evaluate the declared coupled
   cutoff, reciprocal-sampling, and required mixed-corner controls with independent SCF
   occurrences. Produce only a structure-scoped provisional setting
   \(Q_0@S_0\).
2. **Structural convergence.** Use \(Q_0@S_0\) for a separately authorized
   zero-pressure structural route and assess final-cell validity, force criteria,
   pressure residual, allowed cell-mode changes, and exact artifact lineage. A
   provider-reported relaxation success is not by itself an accepted lattice. A
   mechanically qualified result produces \(S_1\).
3. **Final-setting confirmation on \(S_1\).** Repeat a prospectively declared joint
   cutoff/k-point confirmation stencil, including sufficient stricter high-side
   context, and produce \(Q_1@S_1\). A single SCF at the earlier candidate is not a
   convergence confirmation.
4. **Stable-pair decision.** Accept only an exact structure/settings pair
   \((S_*,Q_*)\). If confirmation changes the selected setting, re-relax under the new
   setting and reconfirm on the resulting structure. Continue only within a frozen
   iteration budget; otherwise retain an inconclusive or budget-exhausted result.

Steps 1 and 2 have now produced provisional Gamma-centered K10/42/336 Ry
\(Q_0@S_0\) and provisional
`Si.PrimitiveUnitCell.RightHanded.RelaxedS1`, respectively. The successful
FCC-native relaxation does not transfer \(Q_0\) to \(S_1\). The authorized
Gamma-centered K6/K8/K10/K12 stage at fixed 42/336 Ry has now repeated the declared
K12-reference rule on the exact 758-byte \(S_1\), SHA-256
`d131107753512c53dc0a32b9e07e0081f8277d8eeafcb9fad5f1fc7f153ded03`, and again
selects K10. The separately authorized cutoff stage then reused C42 without rerunning
it, evaluated C30/C36/C48/C54/C60, and again selected 42/336 Ry by the declared
C60-reference rule. Step 3 is complete under the calculation-owned sampled-setting
rules. The operator accepted the resulting exact pair under those rules. A new parent
SCF, construction NSCF, Wannier preprocessing, converter, and provider-eligible
localization occurrence subsequently completed with authenticated lineage. A separately
authorized 408-point direct-parent NSCF then completed the prospective intended-use
comparison. The rank-10 candidate met every valley-position target but did not meet the
indirect-gap or effective-mass targets. The research protocol now selects a
one-variable `C6` construction-mesh successor: Gamma-origin `6 x 6 x 6` with structure,
parent, bands, rank, windows, projections, and optimizer controls held fixed. The prior
408-point parent data become revealed development evidence; a separate 402-point
parent-informed confirmation geometry is frozen with parent values still unobserved.
`C8` is conditional rather than automatic, and `C12` is only a bounded upper diagnostic
after a completed `C8` review; its size alone cannot establish mesh convergence. At
that stage, component-operator and reduction work remained blocked pending a converged,
structurally eligible full source. The exact `C6` NSCF preflight
specified 216 points, 12 bands, one process, zero retries, a 600-second timeout, and a
512 MiB retention ceiling. A later exact authorization permitted one successful
invocation. Its verified saved state was an eligible preprocessing handoff. The fixed
outer window selects 10--12 states per point rather than all 12 everywhere, an
attributable consequence of the refined mesh. One separately authorized
`wannier90.x -pp` occurrence then produced a source-correlated 216-point NNKP with eight
neighbors per point and ten expanded projections. One separately authorized
`pw2wannier90.x` occurrence then produced finite, shape-consistent AMN/MMN/EIG artifacts
with exact NNKP and QEXSD correlations. One separately authorized exact `C6`
localization occurrence then completed natively but did not meet the unchanged
`dis_conv_tol = 1.0e-10` gate by the fixed 2000-iteration budget. Its final absolute
fractional change was `4.679e-8`. The branch is an optimizer-convergence failure with no
provider-eligible operator. One fresh 4000-step disentanglement-budget occurrence then
changed no other coordinate and consumed no failed checkpoint. Disentanglement converged
at iteration 3068, but Wannierisation did not meet its six-step gate by iteration 4000;
the provider rejected the output. The prospective stop rule now forbids automatic
budget extension or `C8` escalation. A separate target-space review identified that the
inherited outer window selected only 10--12 parent states across `C6`. Candidate
`C6-T1` was prepared with outer window `[-6.0, 21.0] eV`, selecting all 12 authenticated
parent states at every construction point, but it remains unexecuted and is no longer
the selected next occurrence. The selected broader-parent stage `C6-B20` changed only
the NSCF parent-band count from 12 to 20, following the factor-two moderate
band-inventory heuristic in pinned `aiida-wannier90-workflows` 3.1.0. One exact,
separately authorized NSCF completed successfully. Its authenticated inventory shows
10--14 states under `[-5.85, 19.02] eV` and 12--14 under `[-6.0, 21.0] eV`; bands 13
and 14 enter both windows, while band 15 remains above `21.0 eV` everywhere. The
separate target-space decision selects `C6-B20-W21` with outer window
`[-6.0, 21.0] eV`, retaining rank 10, the frozen window, and the projection family.
This provides at least two excess outer-space dimensions at every point but does not
establish optimizer convergence or adequacy. The prospective route adopts the pinned
AiiDA precise convergence-derived tuple for the two-atom cell: `conv_tol = 2.0e-9
angstrom^2`, dimensionless `dis_conv_tol = 2.0e-9`, `conv_window = 6`,
`num_cg_steps = 200`, and 40000-step ceilings for both optimizations. This supersedes
the unexecuted hybrid 4000-step preprocessing request. One newly rendered 20-band
preprocessing input was separately authorized and executed exactly once. Wannier90
returned zero, emitted its native NNKP completion line, and the maintained verifier
confirmed the 216 ordered points, lattices, excluded-band inventory, and rank-10
projections. Its authorization is consumed. A deterministic no-execution conversion
preflight now binds the authenticated 20-band saved state and eligible NNKP to fresh
AMN/MMN/EIG output requirements, a 300-second timeout, and a 256 MiB retained-byte
ceiling. One separately authorized conversion returned zero and produced finite,
shape-correct 20-band interface artifacts with exact NNKP-neighbor correlation and
EIG-to-QEXSD agreement within `5.37e-13 eV`. Its authorization is consumed.
A fresh precise-profile localization preflight bound those artifacts with no checkpoint
or failed-output consumption, one process, a 14,400-second timeout, a 128 MiB
retained-byte ceiling, and zero retries. One separately authorized occurrence completed
natively: disentanglement converged at iteration 1517 and Wannierisation at iteration
378. The provider initially rejected the output because it compared matrix coordinates
with the lossy eight-decimal NNKP representation. ProjectKoios corrected the reference
space to the canonical WIN block. No-calculator reverification measured gauge and
`u_dis` residuals of `3.300004713935323e-11`, passing the unchanged `1.0e-10` gate.
The occurrence is provider-eligible; the original rejection remains false-negative
audit evidence. Separately authorized S30 full untruncated characterization then
verified source reconstruction, pair Hermiticity, valleys, curvature masses, and the
complete locality curve without applying spatial truncation. The separately authorized
no-calculator S40 comparison then applied the frozen targets to the revealed 408-point
parent evidence. All six valley-position comparisons passed, but the indirect-gap error
was `12.7605%` against `5%`, all six longitudinal masses failed, and 11 of 12 transverse
masses failed the `8%` evaluation criterion. These discrepancies are revealed
parent-oracle labels, not operational reduction diagnostics. They limit physical-fidelity
claims but do not block controlled spatial truncation or Slater--Koster reduction from
the structurally eligible S30 operator. Parent comparisons remain evaluation overlays;
they do not calibrate operational diagnostics or select a reduction. The reductions,
diagnostic rules, fits, and evaluation definitions must be frozen before the 402-point
confirmation parent values are observed. The S90-through-S110
[controlled-reduction protocol](research-protocol/controlled-reduction-protocol.tex)
formalized this hidden-oracle separation. Separately authorized S90 design then froze
all 18 complete physical-radius shells and the operational tail, operator, spectral,
valley, curvature, and mass diagnostics without selecting a radius or consuming
402-point parent values. Separately authorized S100 then evaluated all 18 masks against
the full source without accepting a radius. Every mask preserves pair closure and pair
Hermiticity; the full-support control is exact; and the onsite-only valley/mass
observables are explicitly undefined. The first three dispersive masks fail to preserve
all declared Delta identities, while later direct and observable changes are retained as
descriptive controlled-reduction evidence. Separately authorized S105 then retained the
383-representative full-support shell: `H_T = H_W`, so the selected spatial-truncation
error is identically zero. No post-observation threshold was created to accept a
nontrivial shell, and the parent numerical-convergence tolerances were not repurposed as
reduction criteria. Separately authorized S110 then stopped at the mandatory
common-state-space gate: the TB-anchored ten-orbital `sp3s*` projection has resolved
rank 9 at Gamma and one additional C6 point under the native-format singular-value
bound. No fit ran, no parameter vector was produced, and S50 remains blocked. The
default disposition is to retain no Slater--Koster reduction from this source. The
current
[hopping-first post-S110 protocol](research-protocol/controlled-reduction-protocol-hopping-first.tex)
preserves that stop and every earlier result. Before any future fit it requires a bound
synthesis of the complete hopping representation and separate channel-specific Pareto
frontiers on the 408-point development inventory while preserving the full-support
consequence. Parent comparisons remain overlays and no new support is selected. Only
then may separately authorized spectral-only feasibility, global-unitary rank-10
fitting, rank-9 projection, or new-source studies proceed. Level 1 reusable geometry,
parameter, Hamiltonian,
symmetry, and serialization foundations are already implemented with synthetic software
verification only. They do not close the hopping-first gates, alter the S110 result, or
authorize Level 2.
The 30-band factor-three adaptation
remains a conditional source-fidelity diagnostic, not an automatic successor or a
prerequisite for controlled reduction.

A changed lattice changes reciprocal vectors. Equal integer mesh tuples therefore do
not prove equal sampling resolution; the confirmation must apply the declared
reciprocal-space rule or explicitly reassess the retained tuple.

Throughout this stage, keep total-energy, stress, fixed-point band/gap, branch identity,
and later curvature requirements separate. Finite adjacent-setting stability must not
be reported as an infinite-basis bound. Outputs must include an independent
compact-result verifier and either an accepted \((S_*,Q_*)\) disposition or a bounded
failure/inconclusive record.

## Stage 3 — characterize the retained band manifold

Begin only from the accepted exact pair \((S_*,Q_*)\). The final parent SCF is a new,
separately authorized route occurrence. A confirmation occurrence cannot double as the
parent in this architecture; changing that boundary would require separate review.

Locate and identity-track the conduction valley rather than assuming the nominal
`Delta_0.85` probe is the minimum. Define disjoint construction and withheld momentum
sets. Retain eigenpair residuals, projector or cluster identities, isolating gaps where
available, and explicit degeneracy handling.

Effective-mass analysis requires a separately reviewed stencil or fit window,
conditioning assessment, and convergence rule; fixed-point band agreement is
insufficient.

## Stage 4 — construct and qualify the Wannier bridge

Subject to separate Wannier90 authorization, freeze projections, windows, meshes,
centers, spreads, convergence status, symmetry conventions, reciprocal sewing, and
energy reference. Compare direct-parent and Wannier bands, projectors, and represented
operators on construction and withheld meshes.

### Pending — qualify a window-remedy Wannier candidate

**Status: pending; no candidate window or successor selected, and no calculator
execution authorized by this task.**

Follow the [current hopping-first protocol](research-protocol/controlled-reduction-protocol-hopping-first.tex):
CSD0, complete CSD1, independent CSD1-V, CSD2, the human CSD3 decision, and HF0--HF4
remain prerequisites to activating a selected successor. The retained
[window diagnostics](reduction/common-space/window-diagnostics/) motivate this task;
pointwise algebraic feasibility is not a qualified Wannier source.
The earlier [source-association review](protocol/input-records/source-association-review.md)
reported an inconclusive nominal/executed geometry identification before the later
full-source identification and source-specific adoption.
The [geometry-identification draft](protocol/decisions/geometry-identification-draft.md)
received [independent review](protocol/decisions/geometry-identification-review.md)
with no remaining technical blockers after a focused wording correction. It remains
unadopted and addresses only a native coefficient-space sub-obligation, not the full
S30 physical-space association required for CSD0.
The subsequent [full S30 identification review](protocol/input-records/s30-state-identification-review.md)
found no blocking findings and conditionally supports that association on the declared
216-point domain. No additional physical map is missing for that bounded association;
off-mesh KS embedding is not a CSD0 requirement. The scientific owner subsequently
[adopted that bounded source interpretation](protocol/decisions/s30-state-identification.md),
with explicit source paths and a [prepared v1 declaration](protocol/input-records/source-state-assertions.json).
The general CSD0 rule and protocol bytes are unchanged; this is not CSD3 or a window
selection. Declaration preparation alone promoted no gate or execution authority.
The separately authorized [CSD1 producer checkpoint](reduction/common-space/rank-diagnosis/)
now contains the 216-point reconstruction, complete geometric construction-index
inventory and actual completion evidence. It preserves two rank-nine points under
the frozen gate. The subsequent authorized [independent CSD1-V checkpoint](reduction/common-space/independent-verification/)
now authenticates the complete real bundle and verifies/correlates all 216 points under
the declared source/uncertainty contract. A strict declaration-link repair kept legacy
request descriptions distinct from content-addressed IDs, without rewriting historical
inputs or changing numeric bounds. The [B4 evidence assessment](controls/orbital-evidence.md)
finds insufficient retained data to authenticate electronic symmetry actions.
The [native symmetry preflight](reduction/common-space/native-symmetry-preflight.md)
distinguishes available wavefunction records and closed Miller sets from the
missing qualified metric action and electronic closure checks. No CSD2 sector
calculation was run; CSD3, HF gates and candidate selection remain stopped.

- [x] Retain and review the compact window-diagnostic results and reproduction scripts,
  with input identities, error assumptions, and the distinction between sampled
  feasibility and unestablished off-mesh behavior, frame smoothness, and fidelity.
  See the [retained checkpoint and bounded review](reduction/common-space/window-diagnostics/validation.md);
  this does not complete CSD1-V or select a new construction.
- [ ] Review the candidate window, parent/interface compatibility, and prospective
  validation criteria. Record any actual window-selection decision under
  [`protocol/decisions/`](protocol/decisions/). Keep historical SSSP development separate
  from production qualification of the required PseudoDojo parent; do not transfer a
  native-reference energy cap unchanged between parents.
- [ ] Prepare an exact preflight and obtain separate authorization for a fresh Wannier
  construction. Reuse authenticated parent/interface inputs only after establishing
  compatibility; old localization matrices are not evidence for the new candidate.
- [ ] Assess native convergence, gauge-aware neighboring-frame consistency, reciprocal
  sewing, and localization through spreads and hopping decay. Finite-grid checks do
  not prove existence of a globally smooth localized frame.
- [ ] Evaluate off-mesh interpolation near Gamma, window-entry boundaries, and conduction
  valleys. Compare gap, valley positions, and electron effective masses against the
  same DFT parent under prospectively declared criteria and adequate sampling and
  derivative controls; separate parent-model error from interpolation error.
- [ ] Reconstruct the trial-to-Wannier overlap from the new matrices over the complete
  construction grid and independently verify the unchanged raw-overlap gate, including
  arithmetic and native-input uncertainty. Do not apply the raw threshold to whitened
  singular values or reuse the old operator's gate result.

Respect the reconstruction, development, and confirmation roles below. Confirmation
geometry and values must not select the candidate window or its criteria; any
confirmation evaluation requires its own freeze and authorization.

### Separated reconstruction, development, and confirmation inventories

Use four reciprocal-space roles without transferring one role into another:

1. the SCF mesh qualifies the self-consistent density under Stage 2;
2. the Gamma-origin `6 x 6 x 6` C6 construction mesh supplies wavefunctions and overlaps
   and establishes finite-transform reconstruction of the frozen Wannier source;
3. the revealed 408-point geometry is the development evaluation inventory for
   full-source-relative hopping characterization and a separate direct-parent evaluation
   overlay; and
4. the frozen 402-point geometry is confirmation-only, while the balanced 108/108 split
   is reserved for a future separately authorized Slater--Koster study.

Freeze every point set in reduced reciprocal coordinates, including its origin, weights,
reciprocal-cell convention, periodic canonicalization, ordering, and any symmetry
reduction or unfolding. The frozen
[402-point confirmation geometry](analysis/construction-mesh-adequacy-recommendation/successor-confirmation-holdout.json)
records its identity and separation checks, but neither its geometry nor any future
parent values may define diagnostics, candidates, Pareto frontiers, truncation selection,
fitting, thresholds, or numerical comparison policy.

The [hopping-first Pareto synthesis contract](analysis/c6-b20-w21-hopping-pareto-synthesis/)
binds the exact S30, S90, S100, and S105 records. For each of the existing 18 complete
shells, it requires separate descriptive frontiers for retained support cost versus
operator error, ordered-spectrum error, gap change, valley measures, and each named
curvature/mass measure, all relative to full $H_W$ on the 408-point development
inventory. It forbids scalarization and does not select a compromise shell. Tail norms
and bounds remain diagnostics, not substitutes for measured channel errors.

Revealed 408-point direct-parent comparisons may be displayed only as evaluation
overlays. Preserve interpolation, truncation-only, and total parent-facing channels
separately, but do not use any parent comparison to calibrate a diagnostic, classify an
internal frontier, select support, fit a model, or set a threshold. The current S105
disposition remains the only selected support: $H_T=H_W$, 383 representatives, and zero
selected spatial-truncation error. The other 17 shells remain descriptive dominated,
nondominated, dominated, interval-overlap-unresolved, or inapplicable evidence under the
selected conservative interval policy; none may be retroactively accepted.

Direct operator differences require an explicitly identified common retained space,
basis or alignment, units, and energy reference. Without that bridge, report matched
spectral and projector diagnostics rather than subtracting plane-wave and Wannier matrix
representations. A finite development or confirmation inventory does not certify a
continuum supremum, eliminate aliasing, or prove Wannier convergence.

The tutorial-scale silicon Wannier preview is a software/integration precursor only and
cannot fill this gate. The first provider-eligible `4 x 4 x 4`, rank-10 lower-energy
frozen-window candidate completed a prospectively frozen direct-parent comparison but
was not adequate for the declared SSSP-pilot intended use. Optimizer changes cannot
repair that scientific disposition. The protocol-first `C6` recommendation changes only
the Gamma-origin construction mesh from `4 x 4 x 4` to `6 x 6 x 6`; all other scientific
and optimizer coordinates remain fixed. Any later band, rank, window, projection,
conditional `C8`, or bounded-diagnostic `C12` revision is a separate decision, and every
calculator occurrence requires its own exact preflight and authorization.

## Stage 5 — freeze the local-model decision problem

Before fitting, declare:

- the finite `sp3s*` hierarchy and every support extension;
- the retained rank and orbital semantics;
- alignment family and group constraints;
- spectral and operator losses with exact normalizations;
- training and withheld sets;
- cost ordering;
- search budgets and global/exhaustive status; and
- thresholds justified from measured numerical floors.

Separate channel optima do not constitute a common witness.
The exploratory [atom-to-bulk comparison](protocol/decisions/atom-to-bulk-operator-reduction.md)
asks a stronger question for selected bond channels: does the same witness retain
independent dimer predictions? Keep that test separate from a bulk refit and from
source-relative spectral feasibility. It adds no mandatory stage or execution authority.

The calculation-local Vogl 1983 LCAO `sp3s*` control now provides the accepted complete
Table 1 transcription and an independently implemented spinless ten-band Bloch
Hamiltonian. It can test representation conventions and later reduction machinery, but
it neither freezes the candidate hierarchy nor supplies evidence of adequacy against the
future accepted first-principles parent.

### Proposed operator-reduction work packages

The [atom-to-bulk design](protocol/decisions/atom-to-bulk-operator-reduction.md)
and [Chapter 21](../../../docs/publications/research-monograph/chapters/tight-binding-slater-koster.tex)
motivate the following work. These are research questions and completion checks,
not a change to the stage order. Start with A1, A2, B1 and B2. Use synthetic
matrices for A1, A2 and B2; B1 is a read-only provenance check with synthetic
negative controls. The [A3 and A4 synthetic controls](controls/diamond-pp-identifiability.md)
tabulate which signed entries identify the two shells and how a Γ-invisible
change can reverse the curvature of a band group's mean energy. The
[B3 and B4 orbital evidence note](controls/orbital-evidence.md) specifies tests
for the second radial trial and distinguishes the Γ window obstruction from the
retained-space overlap failure at index 12. The [C1 atomic-reference design](controls/atomic-reference.md)
separates the proposed occupied Si reference from a zero-occupation probe and
specifies the verification needed before transferring site functions. No atomic
calculation has been run for C1. The [C1–C4 readiness assessment](controls/atom-to-bulk-readiness.md)
identifies the first missing check: verify the final occupied atomic solves
independently of process exit. No C1–C4 calculation is ready to request.
The [D1 provenance dossier](controls/c6-c12-provenance/)
reconciles the historical C6/C12 source spectra and fixed-model predictions.
Evidence admission, figure history and publication remain unresolved. No entry
below grants calculator or evidence-admission authority.

| ID | Question | Completion check |
|---|---|---|
| A1 | Which first-shell interactions can Γ and X distinguish? | Recover both signed `pp` strengths from independent block entries, verify both gauges and exhibit the Γ ambiguity. |
| A2 | Can changing the strengths remove the bond error? | Separate the projected channel errors from the orthogonal remainder; test reversal, rotation and a nonzero remainder. |
| A3 | What happens when more shells contribute? | After A1, tabulate rank, null directions and conditioning by observation set; test held-out entries. |
| A4 | Does equality at Γ preserve curvature? | After A3, compare derivatives along an invisible parameter direction on an isolated band or an explicitly defined cluster. |
| B1 | Which atomic trials does the historical UPF supply? | Check S1/C6/C12 identities and radial channels separately from projectors. Report unavailable bytes explicitly. |
| B2 | What can two auxiliary coordinates represent? | Compare deletion with elimination in an eight-plus-two synthetic model; check coupling rank, energy dependence and excluded poles. |
| B3 | What is the role of the second radial trial? | After B1/B2, specify distinct tests of atomic, crystal-localized and auxiliary interpretations. |
| B4 | Can the retained spaces be identified? | Preserve the rank failure. Determine whether CSD2 has sufficient symmetry evidence; obtain the human CSD3 disposition before continuation. |
| C1 | Which atomic reference can be compared? | After B1, prepare a QE atomic test design binding charge, spin, configuration, radial convention and the exact file. |
| C2 | Can a dimer supply a signed bond block? | The [Si₂ extraction design](controls/dimer-hopping.md) specifies state tracking, separation, isolation, overlap and frame checks. A level splitting alone is insufficient. |
| C3 | Does the block transfer across environments? | The [coordination and bulk transfer design](controls/coordination-transfer.md) uses A2/C2 at fixed separation. Compare compatible states and distinguish changes in termination and orthogonalization from the no-refit prediction error. |
| C4 | Can a second solver read the same file? | The [JDFTx source assessment](controls/calculator-compatibility.md) distinguishes format, augmentation, metric and output support. Exact-file loading and signed trial actions remain unverified. |
| D1 | Which C6/C12 records can be reconciled? | Map historical provider, model and artifact identities; separate construction and interpolated references, roles and admission status. |
| D2 | What support is necessary? | Under the CSD/HF sequence, retain the full-support control and separate channel frontiers. |
| D3 | Which models reproduce the spectrum? | For a separately authorized branch, freeze one source, sampling roles, classes and observables. Distinguish development from confirmation. |
| D4 | Is one candidate compatible? | Report a common witness, justified separation or an inconclusive result. Test dimer transfer separately from bulk fitting. |
| D5 | Which errors reach the effective masses? | Check valley identity, isolation, Cartesian units and stencil stability before attributing curvature errors. |

## Stage 6 — perform joint admissibility analysis

For every candidate, evaluate the spectral set and aligned-operator set under the same
model, support, alignment, and energy reference. Produce either:

- a common witness;
- a reviewed separation certificate for the frozen finite inventory; or
- an explicit inconclusive outcome.

A failed local optimizer is not evidence that the feasible set is empty.

## Stage 7 — withheld validation and attribution

Evaluate disjoint band, gap, valley, mass, projector, operator, and locality channels.
Attribute stable residuals by onsite/hopping block, orbital semantics, symmetry channel,
and support shell where justified. Repeat prospectively declared parent, Wannier,
stencil, map-resolution, and threshold sensitivities.

## Stage 8 — retain and verify

Create a no-overwrite package containing exact inputs, compact outputs, schemas,
provenance, checksums, source identities, candidate inventory, thresholds, independent
verification, plots derived only from verified inputs, and a calculation-facing
technical report.

Only after these gates may Paper D promote authenticated values into a completed
material result. Formal certificates may check exact finite claims but do not certify
Quantum ESPRESSO, Wannier90, binary64 execution, or physical validation.
