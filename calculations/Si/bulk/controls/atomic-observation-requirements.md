# C1 V — proposed observation requirements for Simulations

**Feasibility question, not an implementation request.** Can the Quantum
ESPRESSO provider establish the final radial solver return code for each
occupied state and the augmented valence density actually supplied to the
last converged pseudo potential update? For each observation, identify an
existing verifiable source, an independently checkable alternative, or the
specific gap. Do not change or run QE to answer this question.

The proposed addition to the [stock output inventory](atomic-output-audit.md)
is **seven state codes and one radial vector**, plus the context needed to
identify them. This counts scientific observations for a complete attempt,
not all metadata, diagnostics, solver calls or bytes. It does not require an
orbital history or a new residual calculation inside QE. It assumes verified
stock outputs and sufficient precision to reconstruct the final density.
The [observation comparison](https://github.com/eragasa/ksdft2effmass/blob/b37417e101a18a9420e782c657bf74f6691dad23/calculations/Si/bulk/controls/atomic-observation-comparison.md)
explains why a direct density comparison is preferred here.
The [source assessment](atomic-portability.md) identifies two portability
concerns and separates proposed corrections from observation requirements.

## Scope and event identities

Use only the [C1 V design](atomic-reference.md): one process, one test
configuration, `iswitch=2`, neutral spherical Si, unpolarized, scalar
relativistic, self-consistent PBE, no frozen core, the specified S1 ultrasoft
model with nonlinear core correction, no PAW. No empty probe, generation or
export. The following references are to [QE 7.5 `atomic/src`](https://github.com/QEF/q-e/tree/770a0b2d12928a67048e2f3da8d10d057e52179e/atomic/src),
not a deployed executable. `ld1.f90:33–52` and `run_test.f90:48–84,138–152`
put the all-electron (AE) calculation before the pseudo (PS) test.

| Role in one attempt | Selection and observation | What it must not be confused with |
|---|---|---|
| AE final occupied solves | Five `lschps` returns from the AE iteration that subsequently takes the converged exit (`scf.f90:38–77,128–147`). | An earlier iteration, the PS loop or a new solve after the AE loop. |
| PS occupied update | One `rhos(1:grid%mesh,1)` vector after `chargeps` and at entry to `new_potential` on the PS iteration that subsequently takes the converged branch (`run_pseudo.f90:80–90,120–130,147–158`). | Initialization in `start_potps.f90:30–49`, a discarded iterate, the new potential, or a density recomputed later. |
| PS final solves | Two `ascheqps` returns in the distinct `flag_all=.true.` call after the loop (`run_pseudo.f90:158–168`, `ascheqps_drv.f90:59–97`). | The `flag_all=.false.` call that supplied the density, even with identical state labels and iteration number. |

For each loop bind its own iteration, limit, applied `tr2`, computed mean
squared potential difference in Ry², convergence decision and exit path.
Use evidence adequate to verify the strict comparison, not just a rounded
residual. `dmixp.f90:60–80` also returns at the limit without convergence.
Convergence at iteration 200 is possible; exhausting the loop is not a
qualifying exit. In particular, the final PS call is reachable after failure.
Keep the density associated with its producing iteration **before** selecting
it by that iteration's later decision. Preserve the earlier PS aggregate
error check separately from the reset in the final call. If the selected
iteration or call cannot be established, report the gap, not a guessed match.

## State codes and column association

For each selected solve preserve the raw integer `nstop` on return, before
reuse, aggregation or any reset. Bind it to the role above, configuration,
state ordinal, label, actual solver indices $(n,l)$, spin slot, occupation
and corresponding output role. The expected order is:

| Role | Solver order | Occupations | Radial output order, excluding radius |
|---|---|---|---|
| AE | `1S 2S 2P 3S 3P` | `2 2 6 2 2` | `P.wfc`: `3P 3S 2P 2S 1S` |
| PS final | `3S 3P` with $(n_{ps},l)=(1,0),(2,1)$ | `2 2` | `Pps.wfc`: PS `3S 3P` then paired AE `3S 3P` |

The scalar AE solver takes no angular-partner index (`scf.f90:65–68`). For
`1S 2S 2P` this field is **not applicable**: do not read or invent a core
`jj` value. With `[Ne]`, `el_config.f90:29–32,39–46,62–90,126–157` declares
`jj` as `intent(out)` but assigns it only for the explicit states here.
`ld1_readin.f90:322–335` does not apply the `rel=2` adjustment. Preserve the
defined valence matching fields and PS solver `jjts` separately; they do
not resolve spin-orbit partners. The provider should assess the implications
of the compound match and array copy in `run_test.f90:188–197,243–272`;
do not assume short-circuit evaluation or infer an observed failure.

Here `P` is the prefix. Verify the mapping rather than inferring it from
labels (`el_config.f90:195–208`, `run_test.f90:228–274`,
`write_results.f90:388–422`, `write_resultsps.f90:180–205`). The paired AE
copies can change sign; they are not two more solver returns. Correlate the
actual columns and level records with the selected calls, including the PS
normalization step and subsequent writing. A state label, digest of an
unassociated file or successful process exit cannot establish this chain.

- In V the five AE states are occupied. Record the return before the scalar
  empty-state exception in `scf.f90:65–68`, not the later sum. See
  `lschps.f90:60–75,141–156,268–310` for the return paths.
- On the PS path, `ascheqps.f90:102–104,253–310` can leave the incoming
  level unchanged on failure **or** assign a level despite exhaustion.
  Neither a change nor equality of printed levels establishes status.
  `normalize.f90:39–79` has a separate zero-norm warning. Do not turn a
  normalization result into a solver code or use a code to clear a warning.
- For these routines zero means regular return, one indicates failure.
  Preserve unexpected values and stop on an unsupported profile. A known
  failure rejects the attempt for C1 even if another record is absent.
  A missing return is not zero or a fabricated failure code. Seven observed
  zeros do not certify earlier iterations, residual accuracy or convergence.

## Density at the PS handoff

Let $m$ be `grid%mesh`. Require exactly $m$ finite values in increasing
native row order, bound to the actual imported grid in bohr. Exclude allocation
padding, other spin slots and any interpolation. The quantity is the summed
radial valence electron density per bohr, including the occupation-weighted
monopole augmentation (`chargeps.f90:44–102`). It is neither a three-dimensional
density nor a signed electrical charge. Do not multiply by another spin
factor or $4\pi r^2$, add `rhoc`, clip, smooth or renormalize the data.
`new_potential.f90:47–106` treats the core and volume conversion separately.
`file_charge` is AE; `file_potscf` reports potentials (`ld1_readin.f90:98–114`,
`run_pseudo.f90:93–118`). Neither supplies this vector.

Prefer lossless preservation of the active values, with numeric representation,
precision, ordering, length and integrity evidence. Any lossy alternative
needs an independently justified error bound. The last PS solve does not
repeat the density update. Its implied density must be established separately
from the emitted columns, imported projector and augmentation data, integration
endpoints, quadrature and rounding intervals. No second QE evaluation or
extra orbital export is assumed. Report insufficient precision rather than
silently requesting more output.

For KSD's proposed check let $\widehat D$ be the weighted absolute change
between the two estimated total radial densities, with fixed positive weights
in bohr. Sum channels before taking the absolute value at each row. For total
error bound $b$ and limit $T$, all in electrons, pass if $\widehat D+b\le T$,
fail if $\widehat D-b>T$, otherwise leave unresolved. Include earlier density,
final reconstruction and comparison errors once. A missing bound prevents a
decision. No weights or tolerance are selected. Even agreement does not
verify screening or replace the [radial state checks](atomic-residual-feasibility.md).

## Evidence needed for a feasibility answer

For each of the three roles above, report the source and its limitations,
how to verify selection and association, any unresolved precision or trust
issue, and whether an observation change would be necessary. An inferred
state property is not a recovered return code.

- Distinguish information already observable from any derived quantity or
  proposed change. Bind both PS roles and the AE loop to one attempt, the
  actual opened inputs and executable, complete stdout and stderr, normal or
  abnormal termination, warning contexts and a closed artifact inventory.
  Explain how the association would be checked independently of the producer.
  Never join retries, reuse a prior successful record or discard partial
  failures. Missing, duplicate, extra or contradictory roles invalidate a
  complete observation claim, not necessarily the underlying physical state.
  Retain the [writer audit's warning policy](atomic-output-audit.md#follow-the-state-not-just-the-process)
  even when the codes and density comparison look satisfactory.
- Explain how observation effects on the calculation and its ordinary outputs
  could be excluded or bounded. If this cannot be justified for stock QE,
  identify the missing evidence. Do not assume a changed build is equivalent.
- Check the proposed semantics on invented cases before any native proposal:
  distinguish the two `3P` calls with the same index; a failed final state
  with both unchanged and changed displayed energy; a missing status versus
  an observed error; convergence at the limit versus exhaustion; an earlier
  density from the wrong iteration or attempt; correct length with reversed
  rows; and a missing augmentation contribution. For the last case use two
  matching projectors with nonzero cross terms and an independent [radial
  monopole block](atomic-density-bound.md) distinct from integrated `qq`.
  Test omission of all augmentation, loss of one off-diagonal order and
  substitution of `qq` separately.

Under the [ownership boundary](../simulations/README.md#ownership), Simulations
owns reusable observation, native parsing and provenance mechanics. KSD owns
these scientific roles, comparisons and decisions. This proposal chooses no
wire format, hook, patch, build, deployment or dependency. It grants no data
access, staging, execution, evidence admission or change to [readiness](atom-to-bulk-readiness.md).
