# Which observation would resolve the C1 density check?

**Prefer the earlier augmented radial density for a first feasibility review.**
It already exists at the input to the last potential update. With a verified
reconstruction from the final columns, this one vector supports a two-sided
comparison, without an eigenvalue gap or a global sensitivity estimate.
For a pass-only check, a bound on the distance between normalized orbitals
can require fewer reported numbers. A small report is not necessarily easier
to verify. Neither proposal is a request to change or run QE.

## One question, two calls

Use the [C1 V](atomic-reference.md) one-process, one-configuration,
unpolarized scalar ultrasoft test only. For the occupied $3s$ and $3p$
channels, each of occupation two, compare the earlier density $\rho_o$ used
for screening with the density $\rho_f$ implied by the final columns. Fix the
same radial grid, imported augmentation, units, positive comparison weights
$w_i$ in bohr and proposed tolerance $T$ before observing the result. The
quantity is

$$
D=\sum_{i=1}^{m} w_i |\rho_{f,i}-\rho_{o,i}|,
$$

in electrons, with $m$ active rows and both valence densities per bohr.
Compare the **sum over occupied channels before taking absolute values**.
This is not the net electron-count change, a volume density, an orbital
identification test or an error in the screened potential.

The following points in [QE 7.5 `atomic/src`](https://github.com/QEF/q-e/tree/770a0b2d12928a67048e2f3da8d10d057e52179e/atomic/src)
identify roles, not approved hooks:

1. **Earlier call $o$.** `run_pseudo.f90:80–90` solves occupied states,
   constructs `rhos` and passes it to `new_potential`. The density of interest
   is `rhos(1:grid%mesh,1)` at that handoff on the iteration subsequently
   established to have converged. Do not select the initialization in
   `start_potps.f90:30–49`, an exhausted iteration or a file with the largest
   suffix. `chargeps.f90:44–102` includes the matching projector pairs.
2. **Final call $f$.** After mixing, ionic restoration and `newd_at`, the
   driver calls `ascheqps_drv` with `flag_all` true. It resets `nerr` and
   attempts the orbital solves again in `phits` without repeating `chargeps`
   (`run_pseudo.f90:120–130,147–168`, `ascheqps_drv.f90:59–97`). The energy
   `enlts(ns)` enters `ascheqps` as `e0`. Exhaustion with `nstart==0` or a
   nonpositive final integral leaves the incoming energy unchanged. Even an
   exhausted solve can assign `e0=e` if it reaches the positive-integral
   branch (`ascheqps.f90:102–104,267–269,297–308`). Thus the printed field
   need not be a new level (`write_resultsps.f90:85–89`). `elsdps.f90:94–118,158–197`
   combines earlier density terms with orbital data after the last call.
   The reported total energy is not a second density observation.
3. **Stock files.** For this single configuration `Pps.wfc` includes final
   PS states and paired all-electron (AE) copies, not earlier PS states
   (`run_test.f90:48–64,138–150`, `write_resultsps.f90:180–205`).
   `file_charge` is AE (`ld1_readin.f90:98–114`, `write_results.f90:424–443`).
   Optional `file_potscf` gives potential fields (`run_pseudo.f90:93–118`),
   not the PS charge. No verified inverse from those fields to $\rho_o$ is
   available. See the [writer audit](atomic-output-audit.md).

## Minimum information depends on what is already verified

Assume authenticated attempt and build, actual opened inputs, resolved
channel order, occupations, effective grid and imported data; complete
streams, convergence and warning checks; and adequate final column precision.
Bind each observation to the configuration, iteration, call role and state
where applicable. Require independent bounds on observation error and on
any change caused by observing the solver. A scalar or digest supplied by the
same unqualified calculation is not an independent certificate.

The following are **conditional sufficient inputs** for the density check,
not information-theoretic minima or a complete [execution contract](atom-to-bulk-readiness.md).
The counts exclude common inputs, metadata, bounds and independent checks.

| Route | Additional information if the indicated checks are qualified | What must be independently checked | Decision available |
|---|---|---|---|
| Direct density | One earlier augmented vector ($m$ values). Reconstruct the final density from the final columns. | Actual handoff, radial units, both occupations, projector contractions and both off-diagonal orders, precision of both densities. | Pass, fail or unresolved. |
| Cross-overlap | One lower bound on the normalized absolute cross-overlap or one upper bound on a normalized difference per channel (two scalars), plus both calls' norm information. | Shared positive metric, matched states, reliable near-equality arithmetic and density-map sensitivity for each channel. | Pass or unresolved from the upper bound. |
| State residuals | Four dual residual bounds (two calls by two channels) plus energy, separation and operator-change evidence for each. | Common Hermitian reference per channel, identified target eigenline, certified complement gaps and both operators in a common metric and energy zero. Also needs the overlap route's norm and map controls. | Pass or unresolved from the upper bound. |

For independent replay rather than trusting derived summaries, the two earlier
radial columns ($2m$ values) allow recomputation of overlaps and of the earlier
density. The latter still needs a bound tying it to what the potential update
actually consumed. Residual replay also needs earlier energies and the actual
operator inputs or verified enclosures. If final rounding dominates, improve
that evidence first: exporting an exact earlier vector cannot remove an error
in $\rho_f$. A direct density comparison does not require the orbital metric
for its subtraction, but C1 still requires independent normalization checks.

### Direct comparison

Let $\widehat D$ be computed from the two estimated densities. If their
weighted errors are bounded by $b_o,b_f$ and evaluation error by $b_e$, set
$b=b_o+b_f+b_e$. The reverse triangle inequality gives
$\max(0,\widehat D-b)\le D\le\widehat D+b$. Pass if the upper endpoint is
at most $T$; fail if the lower endpoint exceeds $T$; otherwise withhold a
decision. A single certified enclosure of $D$ would also suffice for that
one decision, but would not permit an independent row-by-row comparison or
explain a discrepancy. Before seeking any earlier field, check whether the
budget remaining after final reconstruction and evaluation is nonnegative.
If $b_f+b_e>T$, even $\widehat D=0$ with $b_o=0$ cannot certify a pass.

### Overlap versus residuals

For exact unit states in a common metric $S$, write $x_t=S^{1/2}u_t$ and
$c=|x_o^\dagger x_f|$ for one channel. Its projector distance is
$d=\sqrt{1-c^2}$. A verified lower endpoint $c_-$ gives an upper bound on
$d$. Close to unity the lost information in $c$ can dominate: an allowed
shortfall $1-c\le\epsilon\le1$ gives $d\le\sqrt{2\epsilon-\epsilon^2}$.
Instead one can bound a **directly evaluated** difference
$\chi=\|x_o-s x_f\|_2$ with any unit phase $s$. Then
$d^2\le2(1-c)\le\chi^2$. Use a phase minimizing the difference for tightness;
this need not fix a transferable orbital sign. Computing the difference from
the same rounded overlap gains no precision. Bound subtraction, metric and
normalization errors even for the direct difference. The metric requires the
integrated `qq` and radial quadrature (`normalize.f90:39–79`,
`int_0_inf_dr.f90:29–53`), not the plain dot product of printed samples.

Alternatively bound $d$ by the sum over the two calls of the dual residual
plus operator change, each divided by the corresponding gap, capped at one.
See the [density bound](https://github.com/eragasa/ksdft2effmass/blob/f0c5eb8c1382e0185f876c186f65b9e5071c24cb/calculations/Si/bulk/controls/atomic-density-bound.md)
for the hypotheses, sensitivity $K_a$ and non-unit and map-error terms. With
unit states and exact maps, both routes give $D\le\sum_a n_a K_a d_a$.
Neither a large upper bound nor a measured rotation proves a large **total**
density change. Favor residuals only when the [state verification](atomic-residual-feasibility.md)
already provides the necessary evidence for both calls. Final-state residuals
alone cannot substitute for the earlier observations.

## Same inputs, different decisions: 202 synthetic cases

This comparison tests the information supplied to each rule. Its tolerances,
precision and matrices are invented, not estimates of QE or Si accuracy.
Use two bins of unit weight, $S=I$, $M_i=e_i e_i^T$ (coordinate bins), so
$K=2$ for both channels. Let $x=(1,1)^T/\sqrt2$, $y=(1,-1)^T/\sqrt2$.
Both final states are $x$ in their separate channel spaces. For each integer
$j=0,\ldots,100$ put $z=j\,10^{-10}$, $c=(1-z^2)/(1+z^2)$ and
$d=2z/(1+z^2)$. Use earlier states $cx+dy$ and $cx\pm dy$, testing both
signs. Each is unit, with the same overlap $c$ and projector distance $d$.
The exact change is $8cd$ electrons for equal signs and zero for opposite
signs: the signed changes cancel in the latter case.

Use $T=8\times10^{-8}$ electrons. For direct comparison round each signed
total bin difference to nearest multiple of $2\times10^{-10}$ electrons and
use $b=2\times10^{-10}$ electrons. For the overlap use one correctly rounded
binary64 value per channel with no other error, and take the lower endpoint
half a spacing below the display (spacing $2^{-53}$ immediately below one).
For the difference use the upper endpoint obtained by rounding $\sqrt{2(1-c)}$
**from exact inputs** upward to a multiple of $10^{-10}$. For residuals take
$H=yy^T$ Ry at both calls, $E=0$, unit gap in Ry and zero operator change.
The earlier dual residual is $d$ Ry, rounded upward in steps of $10^{-10}$ Ry;
the final residual is zero. Use only the specified enclosures, not the hidden
sign choice or a lookup in the generator grid.

| Information used | Pass | Unresolved | Fail |
|---|---:|---:|---:|
| Exact comparison | 152 | 0 | 50 |
| Direct bin differences | 151 | 1 | 50 |
| Rounded absolute overlaps | 0 | 202 | 0 |
| Direct normalized difference bounds | 102 | 100 | 0 |
| Both residuals with gap and common operator, per channel | 102 | 100 | 0 |

At $j=51$ the correctly rounded overlap is one, yet the equal-sign case
exceeds $T$. Even a display of one permits $c=1-2^{-54}$ under nearest-even
rounding, too low to certify this tolerance. Conversely, the two sign choices
are indistinguishable by **exact** overlap magnitudes and residual norms.
Extra digits cannot recover the cancellation. These counts compare the stated
rules on this grid, not the general performance of the methods.

## What remains separate

No route recovers an unrecorded `nstop`. For a claim about solver success,
require status tied to the actual state and call; reject known failures.
Density agreement does not establish radial state accuracy, AE convergence,
phase or consistency of the final screening. The latter still needs an
independent potential check or a justified response bound, including core,
volume conversion, gradients and threshold behavior (`new_potential.f90:47–106`,
`vxcgc.f90:103–123,184–195,226–244`). No route is qualified here without
additional evidence. Simulations owns native observation design; KSD owns
the decision rule. No provider change or native execution is proposed here.
