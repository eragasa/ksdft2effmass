# C1 V — can stock `ld1.x` outputs verify the occupied silicon reference?

**Not on their own.** The printed records can support checks of configuration,
loop termination, radial ordering and some numerical consistency. They do not
report the status of the final pseudo solve for each orbital. That distinction
matters even for the occupied $3s,3p$ reference: QE can return a normalized
column and an energy after exhausting the radial iterations. Neither a failed
Si solve nor a need to modify QE has been demonstrated.

This is a source audit and synthetic verification design for [C1 V](atomic-reference.md),
not a parser, execution preflight or analysis of native data. References below
are relative to [QE 7.5 `atomic/src`](https://github.com/QEF/q-e/tree/770a0b2d12928a67048e2f3da8d10d057e52179e/atomic/src)
at `770a0b2d12928a67048e2f3da8d10d057e52179e`. Assume C1's single
configuration, neutral spherical scalar-relativistic PBE, unpolarized,
self-consistent, ultrasoft, no PAW, no extra probes, no pseudopotential export.
Consider the one-process source path only. Use `P` for the prefix. An actual build, input, file opens,
complete streams and normal termination would require independent authentication.

## Follow the state, not just the process

`ld1.f90:33–74` dispatches mode 2 to `run_test`. For one configuration,
`run_test.f90:48–84,138–152,228–274` matches the labels and angular partners,
sets occupations, calls the all-electron calculation, then the pseudo test and
its writer. `all_electron.f90:41–66` writes the all-electron results before
the pseudo calculation. The two reports use the same variable names `iter`
and `eps0` at different times. Never read just the last occurrence.

1. **Outer iteration.** Both SCF loops have a source limit of 200 and pass
   `thresh=1e-10` to the radial solvers. This is not the input `tr2`.
   `dmixp.f90:60–80` tests the mean squared potential difference against
   `tr2` with strict `<`. Returning from the mixer on iteration 200 does not
   itself indicate convergence. With `noscf` false, the loops leave early
   via `EXIT` or `GOTO` on convergence. Under ordinary Fortran loop semantics
   that preserves the counter (1–200, **including 200**); normal exhaustion
   advances it to 201, with a nonconvergence message. Check both counters and
   both message contexts against the authenticated control flow, not just the
   rounded residual. The writers do not print `conv` itself.
2. **All-electron (AE).** `scf.f90:28–77,128–147` resets `nerr` each
   iteration and reports an aggregate warning on convergence with an error.
   In scalar mode `lschps.f90:60–75,141–156,268–310` tests the energy update
   against `max(abs(e),0.2)*eps`. No turning point or exhaustion can yield
   zero columns and `nstop=1`. For V the states are occupied. The reset for
   an empty state at `scf.f90:68` is a further obstacle for optional S, not
   an explanation of V. No table lists each AE return code.
3. **Pseudo (PS).** `run_pseudo.f90:48–51,80–90,120–130,147–168` checks
   the aggregate for the occupied call on convergence, then calls
   `ascheqps_drv` again with `flag_all` true. V requests the same two labels
   twice at this boundary. These are distinct solves. `ascheqps_drv.f90:59–97`
   resets `nerr`, calls the solver, calls `normalize`, then sums `nstop`.
   The caller proceeds to the energy calculation without testing the new sum.
4. **Why normalization cannot close the gap.** `ascheqps.f90:77–104,130–135,221–225,253–310`
   tests `abs(de)<thresh`. On loop exhaustion it sets `nstop=1`. If inward
   integration has supplied a nonzero `nstart`, control can continue through
   the tail calculation and, for positive integral, normalize and assign
   `e0=e` **without clearing the failure**. The last energy update can even
   follow the last integration. The outer ultrasoft normalization does not
   repair either problem. This is a possible source path, not an assertion about
   its frequency or the Si input. Node warnings are also rate-limited by
   `first(nam,lam)` (`ascheqps.f90:185–191`); warning counts are not solve counts.

Preserve stdout as well as stderr. [QE `infomsg`](https://github.com/QEF/q-e/blob/770a0b2d12928a67048e2f3da8d10d057e52179e/UtilXlib/error_handler.f90#L97-L120)
writes to stdout. Reject reported solver errors, nonconvergence, node warnings
and zero-norm fallback under C1. A missing or contradictory stream prevents
verification. Even a complete, consistent transcript does not recover the
unchecked final PS status.

Also check the initial guess. Mode 2 sets `tm` (`ld1_readin.f90:308`).
Before the PS loop, `run_pseudo.f90:63–66`, `start_potps.f90:73–113` and
`compute_phi_tm.f90:64–70` lead to `find_coefficients` for occupied states.
`trou.f90:74–82` can report `giving up minimization` through `infomsg` under
the name `find_coeff` and return. Preserve both and stop for review if unresolved.
This diagnostic is not a final state return code.

## What the stock writers reveal

For `[Ne] 3s2 3p2` and `3s2 3p2`, `el_config.f90:39–46,62–90,127–157,195–208`
expands the AE core and renumbers the PS states within each angular channel.
Expect 14 AE electrons and four PS electrons; the PS pairs $(n_{ps},l)$ are
$(1,0)$ and $(2,1)$, not $(3,0)$ and $(3,1)$. Match by role, label, angular
channel, spin and occupation. Do not infer the actual opened UPF from a title,
a functional name or those counts.

| Source and output | Verification possible | Limit |
|---|---|---|
| `write_results.f90:42–80,212–222`, `write_resultsps.f90:36–92,133–137` — stdout | Correlate the AE and PS sections, functional, charges, spin settings, mesh summary, levels, occupations and SCF diagnostics. `eps0` uses `1pe8.1`, `tr2` uses `1pe7.1`, `iter` uses `i3`. | Rounded fields cannot establish an exact threshold comparison. The iteration counts concern the outer loops, not the inner radial iterations. |
| `write_resultsps.f90:47–92,144–155` — `P.test` and stdout | Check both PS rows and the AE, PS and AE-minus-PS energies in Ry. Unit 13 uses format 400 (`f15.5` for all three). The first configuration supplies total energies. | The stdout `!` marks a difference whose absolute value is at least `0.005` Ry, not a solver error code. High verbosity gives `f15.8` for that difference on stdout, not for the two levels in this table or the `P.test` rows. |
| `write_results.f90:321–381,388–422` — AE report and `P.wfc` | Compare printed same-channel integrals (`f10.6`) and radial moments with separate quadrature. Expect radius then `3P 3S 2P 2S 1S` with C1's output cap of seven. | The AE integral table is not a PS ultrasoft norm. Check the discrete integration rule, not an assumption that the printed norm is exactly one. |
| `write_resultsps.f90:180–205`, `write_files.f90:30–40` — `Pps.wfc` | Expect radius then PS `3S 3P`, then phase-adjusted AE `3S 3P`. Both radial files use `f20.12` per field, one row per imported grid point. | The duplicate labels are intentional. The phase adjustment applies to the AE copy, not the PS column. This writer does not fix the transferable C1 sign. |

To check the copy, scan from the last radial row inward. QE selects the first
product of PS and standalone AE samples with absolute value **greater than**
`1e-12`, then multiplies the AE column by its sign. If none qualifies the
loop need not produce a unit sign: it leaves the last product in `phase`.
Use intervals for both factors. Require a resolved crossing with all later
radii excluded, a resolved sign and agreement of the entire copied column.
If ambiguous, do not choose the sign that best fits a bond. Independently
establish the C1 phase against the frozen reference before transfer.

### Additional files are not a complete screened operator

- `write_results.f90:424–475` can write AE charge via `file_charge` and also
  calls a writer for **`vx.pot`** in the scalar, one-spin case. The latter
  uses `status="replace"` without the prefix or a local `ionode` guard.
  Distinct prefixes alone do not isolate attempts. Require fresh working
  directories, a verified single-writer arrangement and a complete file
  inventory. `vx` is associated with exchange paths (`ld1inc.f90:257–262`,
  `new_potential.f90:119–140`), not the full PBE potential. Assign it no
  operator meaning here.
- `ld1_readin.f90:98–120,160–170` allows `file_potscf` in `&test`, blank by
  default. For the non-PAW one-spin path, `run_pseudo.f90:84–130` writes
  optional iteration files **before** mixing. The three fields are radius,
  $V_{new}-V_{in}$ and $V_{new}$ (`3e26.15`), after subtraction of `vpsloc`
  from the current total potential to obtain $V_{in}$. Thus the last file
  can constrain the input screening potential by subtraction. On convergence
  the mixer leaves its second array unchanged (`dmixp.f90:60–80,174–187`,
  `vpack.f90:10–18`). QE restores the local ionic term and calls `newd_at`.
  A last `Vnew` column alone is not the potential used for the final solve.
- The files do not directly give the screened `ddd`, state return codes or
  final action. `newd_at.f90:31–51` combines the bare coefficients and
  integrals of augmentation against the total local potential. A reconstruction
  would have to bound cancellation, imported data, quadrature, endpoint and
  arithmetic errors. `file_screen` in the generation namelist
  (`ld1_readin.f90:120–147`) is not an equivalent `&test` field. Do not
  switch to generation mode to obtain more output.

## What a residual alternative would have to establish

Check self-consistency separately from the state equations. The last PS
update constructs the density from the occupied call. QE then replaces the
orbitals in the final all-state call without repeating `chargeps` or
`new_potential` (`run_pseudo.f90:81–87,164–168`). The energy calculation
uses existing density terms alongside final orbital contractions and levels
(`elsdps.f90:95–118,158–197`). Neither the printed total energy nor the last
mixing diagnostic independently verifies that the emitted occupied columns
regenerate that density. Require a check or bound on their consistency with
the density and screened operator, even if their state residuals are small.

For PS, bind the same screened operator and overlap to the same radial column,
energy, grid and boundary conditions. Authenticate the effective imported
quantities, not just the UPF filename: `import_upf.f90:42–93,105–146,161–162`
loads the grid, local potential, radial projectors, integration extents,
`qq`, augmentation and core data. Reproduce the radial $dr$ metric of C1,
including the small-radius series and logarithmic Simpson weights
(`normalize.f90:39–79`, `int_0_inf_dr.f90:29–53`). The pseudo norm warning
substitutes one when `abs(work1)<1e-10`; it does not certify a unit norm.

For a separately justified finite generalized representation, an independent
check could bound $H u-E S u$ in a specified dual norm, with $u$ the pseudo
radial column and $E$ in Ry. For example, at fixed $u$ a level half-width
$h$ alone contributes at most $h\|S u\|$ to the residual uncertainty. Include
column, operator, boundary and discretization uncertainties separately. This
is not a claim that QE emits such matrices or uses this residual to stop.
The AE scalar-relativistic equation has energy-dependent terms
(`lschps.f90:130–166`); do not reuse the PS residual without justification.
Require a separate AE check, state identification and error budgets. A small
residual cannot reconstruct a historical return code or overrule a known error.
Neither a complete independent residual route nor sufficient precision for it
has been established. Whether further provider observations are needed remains
open.

## Synthetic verification design

The following are **invented controls**, not QE output or adopted tolerances.
Use independent fixed fields and expected roles, not a reader's own writer.
Simulations would verify native decoding, stream association and status capture;
KSD would decide whether the evidence supports the proposed use. A pass in
one row concerns only that check. No reader or maintained test is added here.

| Control | Independent input and expected outcome |
|---|---|
| Attempt identity and structure | Give the two radial files different attempt IDs with matching prefixes, then separately omit a row, duplicate a radius, append a column, truncate a field, inject `*****` or a nonfinite number. Reject each. A finite extra column is not another trial. |
| State association | Keep the labels fixed. Use distinguishable PS and AE `3P` columns, then swap them in the paired file. The AE-copy check must fail. Reject an extra occupied `4S`, a changed PS electron count or a missing AE partner. |
| Outer-loop boundary | With synthetic `tr2=1e-14`, take last-step residuals `9.99e-15`, `1e-14`, `1.001e-14`. All can display `1.0E-14` under nearest formatting. Only the first converges; expect counter 200 versus 201 and a warning for each exhaustion. Do not classify from the rounded text alone. |
| Initial guess | Insert the `find_coeff` minimization message before otherwise clean PS reports. Require a separate initial-guess warning and withhold use pending disposition; do not assign an orbital `nstop` from it. |
| Final status | Hold the SCF reports, levels, unit norms and exit zero fixed. In a separate synthetic observation for the last PS call change `3P` status from zero to one: reject. Remove the observation with no independent residual: unverified. A successful earlier call cannot fill the gap. |
| Tail sign | In order of increasing radius take standalone AE samples `(1,2e-6,1e-7)` and PS samples `(1,-2e-6,1e-7)`. The selected product is `-4e-12`; expect the entire AE copy negated. With both columns `(1e-6,1e-6)` the exact products equal the strict threshold; the writer has no qualifying point and rounded observations do not resolve a phase. |
| Metric | Let an invented quadrature give plain squared norm `3/4`, one projector contraction `1/2` and `qq=1`. The augmented squared norm is `1`, not `3/4` or `5/4`. Separately require rejection of a zero-norm warning, a negative norm or unresolved positivity. |
| Level precision | Under verified nearest formatting `f15.5` gives half-width `5e-6` Ry. AE and PS values `-0.200004` and `-0.199996` both display `-0.20000` while their difference displays `-0.00001`. The three rounding intervals are consistent. Reject a reported difference `-0.00003` with the same level fields. Never require exact subtraction of displays. |
| Difference flag | Exact synthetic AE-minus-PS differences `0.004999` and `0.005001` Ry both round to `0.00500` in the low-verbosity table. Expect `!` only for the second. The `P.test` format has no such marker. Do not infer the flag or state success from that file. |
| Screening diagnostic | For a synthetic pre-mixing row with difference `0.25` and new screening `1.5` in Ry, expect input `1.25` Ry. With local ionic term `-2` Ry the restored value is `-0.75` Ry, not `-0.5` Ry. This checks signs and ordering only, not convergence or a complete action. |

The [rounded-record experiments](atomic-rounded-records.md) compare which
level, column, potential and density observations can resolve a decision in
small synthetic problems.

Keep explicit failures distinct from missing evidence. Neither permits V to
supply [dimer trials](dimer-hopping.md). The optional empty channel, other
spin profiles and cross-solver comparisons require their own checks. This note
changes no [bulk gate](../research-protocol/README.md) and grants no native
access, build, instrumentation, execution or evidence-admission authority.
