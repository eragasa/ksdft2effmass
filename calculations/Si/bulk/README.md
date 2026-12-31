# Bulk-silicon parent qualification and reduction

This is the canonical publication-independent calculation owner for the prospective
bulk-silicon parent, Wannier bridge, and joint spectral/operator reduction used by
Paper D (`Ragasa2026d`). Paper D consumes this calculation; it does not own or rename
the calculation evidence.

## Native payload locations

Native silicon occurrences are stored at
`~/projects/ksdft2effmass/Si/bulk/<occurrence>/`; the path migration preserved every
payload's bytes.
See the [explicit location contract and replay boundaries](protocol/path-migrations/native-storage-001/README.md).
Frozen execution records retain their original paths; they are not fresh
execution authority or automatically portable run commands.

## Repository layout

The first repository-family migration is applied: the retained CSD1 producer
checkpoint now lives in
[`reduction/common-space/rank-diagnosis/`](reduction/common-space/rank-diagnosis/),
with its original run under `executions/csd1-run-001/`. Seven files were moved;
all five retained outputs are byte-identical. Live navigation, the verifier's
input locator and checkpoint tests use the new location. The old producer
directory is absent from this checkout.

The [per-file migration record](protocol/path-migrations/csd1-checkpoint-001/README.md)
explains preserved historical locators. The second tranche also rehomed the
[independent-verification family](reduction/common-space/independent-verification/),
preserving both attempts and all nine retained files. Its adapter uses the new
repository-root depth; verifier arithmetic remains unchanged. The third tranche rehomed the
[window-diagnostic collection](reduction/common-space/window-diagnostics/),
including its unchanged replay source and retained evidence. The six shared input
descriptions and reviews are now in [`protocol/input-records/`](protocol/input-records/), with
their contents unchanged. The old window-diagnostic directory is gone. Existing producer
implementation and inputs remain in place; the rest of the migration is pending. This repository
rehome does not move native data or software to the expected `~/projectkoios/`
workspace or `~/qe/` installation root, or authorize a new scientific run.

## Status

**Planning and evidence aggregation; no accepted production parent.** A previously
executed direct bootstrap matrix contains nine SCF and nine linked diagnostic NSCF
invocations. Its compact records were audited successfully. Human disposition selected
C48/K8 (48/192 Ry and a shifted $8\times8\times8$ mesh) as provisional finite-setting
parameters, not as accepted production or infinite-setting values. The result does not
locate the conduction valley, establish effective-mass convergence, or validate a
silicon Hamiltonian.

The IEEE diagnosis classifies an external OpenCL-startup trap and a separate
cross-BLAS, cross-MPI `ZHEGVX` divide-by-zero during initial-wavefunction
subspace diagonalization. Its effect on retained observables and the origins of the
remaining reported IEEE classes are unresolved. The successor
[provisional-use disposition](provisional-use-disposition.md) permits explicitly
labelled downstream development and exploratory analysis while retaining these limits.
Production and publication-grade acceptance remain pending, and this directory
authorizes no additional Quantum ESPRESSO or Wannier90 execution.

## Prospective parent and retained development source

The future common B/Si/P baseline is **PseudoDojo ONCVPSP v0.5, PBE,
scalar-relativistic, stringent**, as selected by the
[pseudopotential-library specification](../../../specification/dft-pseudopotential-library/v1/index.md).
Exact current native-file identities and convergence remain pending; this selection
is not a production-qualified parent. Final B:Si acceptor/SOC work retains its separate
fully relativistic branch with a matching Si host.

The existing common-space diagnosis targets the retained **SSSP 1.3.0 PBE Efficiency**
Wannier source under its own authenticated identities and development limits. It does
not relabel that source as PseudoDojo, inherit its cutoff or structure qualification,
or require repeating the native calculation merely because the prospective parent
family differs.

## Local artifact storage

The completed native Quantum ESPRESSO and Wannier90 occurrence directories are stored
outside Git under:

```text
~/projects/ksdft2effmass/Si/bulk/
```

In particular, the retained `C6-B20-W21` rank-10 Wannier Hamiltonian is:

```text
~/projects/ksdft2effmass/Si/bulk/si-accepted-s1-wannier90-localization-c6-b20-w21-aiida-precise-v1/run/silicon_hr.dat
```

Its associated `silicon_wsvec.dat`, `silicon_u.mat`, `silicon_u_dis.mat`, checkpoint,
interface, and localization outputs are in the same external occurrence directory.
The repository retains compact evidence and authenticated external-artifact inventories;
the absence of these larger native files from the Git worktree does not mean that the
calculation must be repeated.

## Ownership boundary

This root owns the forward-looking scientific plan, source crosswalk, verified-input
analysis boundary, and calculation-facing technical report. It does not copy or mutate
historical records. Those remain at their provenance-bound locations:

- [`calculations/bulk-silicon/`](../../bulk-silicon/) — reference snapshots, tutorial
  reproductions, smoke comparisons, and the provisional direct convergence bootstrap;
- [`silicon-wannier-kinetic-preview` at exact historical revision `8d75f7ca`](https://github.com/eragasa/ksdft2effmass/tree/8d75f7ca6c590d9cd3c98fcbfc0a15579696b59b/calculations/ICMSEP2026/conference/paper_1/silicon-wannier-kinetic-preview)
  — tutorial-scale Wannier90 extraction, excluded from production admissible sets;
  the superseded tree is absent from the current branch but remains revision-addressable.

Reusable calculator, unit, operator, and analysis contracts remain with their installed
library owners. Workflow integration is intentionally outside this extraction.

## Contents

- [`canonical-layout-migration.md`](canonical-layout-migration.md) — target hierarchy,
  pre-move inventory, applied CSD1 checkpoint rehome and remaining migration work.
  The retained outputs were relocated without changing their bytes.
- [`protocol/decisions/qe-simulation-design-from-rankn.md`](protocol/decisions/qe-simulation-design-from-rankn.md)
  — new-parent QE campaign design derived from finite-rank workflow lessons and the
  authoritative bulk specifications; planning only, with no execution authority.
- [Atom-to-bulk operator reduction](protocol/decisions/atom-to-bulk-operator-reduction.md)
  — exploratory test of whether a Si dimer can predict crystal hopping blocks
  without a bulk refit. Includes a first-shell example of cancellation at Γ.
- [`development-plan.md`](development-plan.md) — gated calculation sequence from the
  audited bootstrap through a retained joint-fidelity result.
- [`provisional-use-disposition.md`](provisional-use-disposition.md) — successor
  decision permitting labelled downstream development without accepting a production
  parent or authorizing new calculator execution.
- [`evidence-crosswalk.md`](evidence-crosswalk.md) — exact predecessor locations,
  evidence classes, permitted uses, and non-transfer rules.
- [`simulations/`](simulations/) — documentation-first scientific, architecture,
  execution, verification, and readiness contracts for future Project Koios-backed
  simulation stages; currently contains no runnable production stage.
- [`analysis/`](analysis/) — verified-input analysis boundary and current
  supportable conclusions.
- [`controls/vogl-sp3s-star/`](controls/vogl-sp3s-star/) — the Vogl 1983 LCAO
  `sp3s*` reference model, kept separate from the DFT and Wannier calculations.
- [`common_space/`](common_space/) — calculation-owned CSD0/CSD1 producer and
  independent CSD1-V verification implementation, not a supported library package.
  The [retained producer checkpoint](reduction/common-space/rank-diagnosis/) and
  [independent verification checkpoint](reduction/common-space/independent-verification/) cover
  all 216 construction points under the declared source/uncertainty contract.
  The two rank-nine failures remain; verification/correlation is not rank-ten
  admission. CSD2 electronic symmetry actions and a CSD3 successor disposition
  remain unestablished; no fit or production qualification follows.
- [`evaluation/development-parent-comparison/`](evaluation/development-parent-comparison/)
  — saved comparison with the 408 revealed DFT points, including the earlier
  result and later correction; separate from the unobserved 402-point data.
- [`evaluation/conduction-gauge-sensitivity/`](evaluation/conduction-gauge-sensitivity/)
  — saved comparison of the blocked 500- and 1000-iteration operators; neither
  becomes an accepted source or a validated effective-mass model.
- [`evaluation/source-relative-band-edge/`](evaluation/source-relative-band-edge/)
  — saved non-SOC band-edge comparisons, multiband amendment and original figures;
  preservation relative to the Wannier source, not physical silicon validation.
- [`evaluation/independent-convention-verification/`](evaluation/independent-convention-verification/)
  — saved mass-convention and displacement-inventory checks; this is not a full
  independent reconstruction of the silicon Hamiltonian.
- [`technical-report/`](technical-report/) — calculation-facing synthesis and links to
  the detailed design and retained audits.

The former calculation-owned tight-binding/Slater--Koster incubation has been retired.
Reusable mechanics are consumed from the pinned Project Koios PhysKit revision, while
KSD's concrete diamond composition is maintained under
[`python/src/ksdft2effmass/model_systems/slater_koster/`](../../../python/src/ksdft2effmass/model_systems/slater_koster/).
No calculation compatibility namespace or fallback remains.

## Nonclaims

This root does not establish production convergence, an infinite-basis result,
experimental agreement, pseudopotential transferability, a qualified Wannier model,
an adequate tight-binding model, or scientific validation. It authorizes no protected
execution, evidence promotion, publication, or release.
