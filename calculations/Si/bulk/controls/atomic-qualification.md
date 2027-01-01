# C1 V — occupied silicon reference qualification checklist

**Not ready to request execution. No occupied reference is qualified.**
The [C1 question](atomic-reference.md) compares all-electron (AE) and
pseudo (PS) states. Could the occupied PS
$3s,3p$ radial functions of one neutral spherical Si atom supply signed
trial shapes? This does not test an empty $4s$ state or determine a hopping.
The scope is the specified S1 ultrasoft model, scalar-relativistic PBE,
one process, one unpolarized spin slot and one configuration in
self-consistent `ld1.x` mode 2. It excludes frozen core, PAW, generation and export.

Read the sections in order. The first records what source review established.
The unchecked items describe **missing evidence or decisions**. For each,
record the responsible owner, exact evidence identity, check and disposition.
Do not mark an item complete on the strength of a later result. No checklist
entry grants permission to perform another action.

## What source review resolved

The following conclusions concern [QE 7.5 at the audited revision](https://github.com/QEF/q-e/tree/770a0b2d12928a67048e2f3da8d10d057e52179e).
The review identified the affected paths and proposed corrections. It did
not establish that stock QE satisfies these requirements. Static review of
a correction and synthetic checks on extracted statements with stand-ins
cannot establish the behavior of a complete build. Require independently
reviewable evidence for the exact provider revision used.

| Source question | Conclusion for V | What must still be demonstrated |
|---|---|---|
| [Scalar core and backups](atomic-portability.md) | Define the scalar comparison field inside core expansion. Avoid unneeded whole-array backups. No physical core angular partner is observed. | Defined operands on the selected path, all nine intended same-angular-momentum pairs, PS-to-AE mapping to slots 4 and 5, preserved energy bookkeeping. |
| [Ultrasoft monopoles](atomic-portability.md) | A zero contraction cannot define a missing operand. The proposed correction copies the packed radial zeros for unlike angular momenta into both orders of the active monopole array. | Check the actual import, initialization and iterative use. For the expected six projectors, preserve 12 equal-label entries and define 24 unlike-label zeros per row. Keep radial augmentation distinct from integrated `qq`. |
| [Ionic valence](atomic-charge-grid.md) | Define provisional mode-2 `zval` from occupations before reading it. The later UPF assignment overwrites it. | Check the two occupation lists, the opened file's identity, its independently decoded valence and the applied value separately. A provisional four does not check the import. |
| [Radial extent](atomic-charge-grid-controls.md) | Limit both subtraction operands and the destination to active rows. After the mixer returns, restore the ionic term before the driver branches on convergence. | Check actual read and write sets, repeated and terminal passes, and projector endpoints. Unchanged final values can conceal extra accesses. |

The [invented controls](atomic-portability-controls.md) distinguish these
kinds of evidence. No failure of a particular Si calculation follows from
an uncovered source read. Treat any corrected or observed build as a distinct
candidate until its identity, scope and numerical effects are established.

## Before requesting a calculation

Under the [ownership agreement](../simulations/README.md#ownership), KSD
sets the scientific checks and decides use. Simulations owns provider
preparation, observation, execution and native parsing. Review the following
without relying on any future result to choose its own acceptance criteria.

- [ ] **KSD — freeze the comparison.** Specify exact input bytes and resolved
  controls, including occupations `[Ne] 3s2 3p2` and `3s2 3p2`, mixing,
  thresholds, iteration limits, warnings, units, energy reference, radial
  convention and intended use. Fix the independent verifiers, tolerances
  and error allocations for the numerical checks below. Synthetic limits
  and writer field widths are not Si accuracy requirements.
- [ ] **Simulations — establish source and observation coverage.** Bind a
  reviewable source revision, any corrections and regression evidence to
  the selected profile. Check failure paths and unaffected modes. Separately
  specify how to capture, correlate and independently verify the [three
  events](atomic-observation-requirements.md#scope-and-event-identities)
  below. Bound the effect of observation on the computation and ordinary
  outputs. Qualify the reader against missing, duplicated, reordered and
  cross-attempt records. Stock files alone do not supply the proposed data.
- [ ] **KSD and Simulations — establish feasibility.** Demonstrate that the
  available fields support independent checks of both radial problems and
  screening. Propagate [rounding uncertainty](atomic-rounded-records.md).
  In particular, if the combined error bound for final density reconstruction
  and evaluation exceeds the comparison limit $T$, improving the earlier
  export alone cannot certify a pass. Identify missing observations instead of relaxing a tolerance.
- [ ] **Preparatory authority — obtain explicit approval for each action.**
  Source changes, instrumentation, builds, dependency changes, native access
  and staging are not authorized by this assessment. For any later approved
  S1 access follow the [specified migration and byte checks](atomic-reference.md);
  no discovery, substitute file or three-copy B1 invocation. Resolve rights,
  clean source and provider revisions, toolchain, flags, linked libraries and
  exact executable identity before requesting a run.
- [ ] **Execution owner — submit a bounded V-only request.** Apply the
  [preflight categories](../simulations/execution-contract.md#calculation-preflight-record),
  not the bulk route. Require one process and a verified single writer for
  each artifact, including `vx.pot` outside the prefix. List occurrence,
  command, expected outputs, calls and retries, fresh isolated roots,
  wall time, threads, memory, scratch and
  retained-byte limits, failure retention and stop rules. No resources are
  assigned here. Obtain explicit authorization before any invocation.

## Evidence required from a separately authorized attempt

- [ ] **Attempt and import.** Independently bind the actual build, opened
  input and S1 bytes, settings, start, exit, complete stdout and stderr,
  writer identities and closed artifact inventory to one attempt. Verify
  single-writer ownership against the preflight. Retain failures; never join
  retries. Verify the applied 14 AE and four PS electrons,
  both neutral, header and imported charge, functional, grid, cutoffs,
  projector order, ionic potential, nonlocal data and nonlinear core correction.
- [ ] **Convergence.** Bind each loop's iteration, applied `tr2`, mean squared
  potential difference in Ry², strict `<` decision and exit. Convergence on
  iteration 200 is possible; exhaustion is not convergence. Preserve the
  occupied PS aggregate check separately. Apply the [warning policy](atomic-output-audit.md#follow-the-state-not-just-the-process)
  including the initial-guess diagnostic. Do not infer success from silence.
- [ ] **AE pass.** On the subsequently converging AE iteration, associate five
  raw `lschps` returns in `1S 2S 2P 3S 3P` order with the reversed standalone
  `P.wfc` columns, excluding the radius. Here `P` denotes the prefix.
- [ ] **PS handoff.** On the PS iteration subsequently confirmed converged,
  bind the occupied-call `chargeps` result `rhos(1:m,1)` to the actual input
  of `new_potential`, $m$ the active mesh length. Require the complete ordered
  augmented radial valence density in electrons per bohr, not initialization,
  AE charge, a potential file or a later reconstruction.
- [ ] **Final PS pass.** Bind two raw `ascheqps` returns from the separate
  post-loop all-state call to PS `3S 3P`, solver indices `(1,0),(2,1)`,
  normalization, levels and the first two radial columns of `Pps.wfc`.
  Verify the following two phase-adjusted AE copies independently. Match
  `P.test` and both streams by role. Changed and unchanged printed energies
  can both accompany a failed solve.

## Numerical checks before using any trial

- [ ] **State and metric.** Verify radial $u=rR$ on the imported grid in
  bohr, AE norms with $dr$, and PS norms and positive Gram margins with
  `qq` augmentation once. Check the origin rule, logarithmic quadrature,
  each `ikk`, matching, boundaries, tails and discretization. Establish
  [state accuracy](atomic-residual-feasibility.md) for the actual operators:
  the AE equation depends on energy and potential derivatives; a generalized
  PS residual needs the screened coefficients and overlap. A mixer residual
  and seven zero codes cannot establish accuracy or state identity.
- [ ] **Density.** Independently reconstruct the density implied by the final
  PS columns, using both ordered projector cross terms. Sum occupied channels
  before taking absolute differences. With positive weights in bohr use the
  [direct comparison](atomic-observation-comparison.md#direct-comparison):
  $D=\sum_i w_i|\rho_{f,i}-\rho_{o,i}|$ in electrons, with $o$ the earlier
  handoff. For estimated change $\widehat D$, total error bound $b$ and
  limit $T$, pass if $\widehat D+b\le T$, fail if $\widehat D-b>T$,
  otherwise leave unresolved. Count both density errors and evaluation once.
  An [upper bound alone](atomic-density-bound.md) above $T$ is not failure.
- [ ] **Screening.** Independently compare the screening implied by the
  **final** PS columns with the input screening actually used for that final
  solve, directly or through a justified enclosure. Account for ionic
  restoration and the rebuilt screened nonlocal coefficients. Reproducing
  only the earlier update or passing the density check is insufficient.
  Use a common potential reference, correct volume conversion, Hartree and
  PBE gradient terms and threshold branches. Include the PS core correction
  in exchange and correlation, not in valence normalization. Check AE
  consistency separately with its own density, input and nuclear term.
- [ ] **Correspondence and sign.** Compare matched AE and PS levels and
  exterior shapes. Compare the authenticated `PP_PSWFC` candidates with
  solved PS states in the same radial convention and metric. Report norms,
  phase-independent squared overlaps and tail differences. Verify the
  writer's tail sign separately from a resolved
  signed overlap with a fixed trial reference. Record right-handed axes,
  interpolation, tail and projection errors before considering transfer.

## Decision

Reject a known solver failure, nonconvergence, prohibited warning, norm
fallback or demonstrated numerical violation. Preserve known failures even
with incomplete records. Reject inconsistent associations as evidence;
missing evidence or an unresolved bound leaves the affected claim unverified,
not an observed solver failure. Neither disposition permits transfer.

The seven returns and one vector are the proposed direct route. A separately
qualified residual alternative could support a state claim under [C1](atomic-reference.md),
not recover a missing return, override a known failure or certify the earlier
density. No such alternative is qualified here. A complete record would still
need explicit scientific review. At most V could supply candidate shapes;
recompute the trial Gram matrix in each recipient's own metric. No optional S,
dimer, bulk or [downstream gate](atom-to-bulk-readiness.md#effect-on-the-bulk-reduction)
is cleared.
