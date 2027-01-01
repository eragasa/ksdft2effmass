# Can an independent residual check avoid modifying `ld1.x` for C1 V?

**Not established.** A verifier could test properties of the emitted occupied
states without recovering the solver's return codes. Stock text contains more
information than the five-decimal pseudo levels suggest. But no qualified
bounds yet connect those records to both radial equations and the density
that produced the screening. Do not request a run on this basis. Nor does
this gap alone justify modifying QE.

Scope: the [C1 occupied comparison](atomic-reference.md), one process,
one neutral, spherical, unpolarized scalar-relativistic Si configuration,
PBE, the historical S1 ultrasoft model, no PAW. This assessment extends the
[writer audit](https://github.com/eragasa/ksdft2effmass/blob/49776c4adcf25cbbda6206954cfb8d7ff775521e/calculations/Si/bulk/controls/atomic-output-audit.md).
Source locations refer to [QE 7.5 `atomic/src`](https://github.com/QEF/q-e/tree/770a0b2d12928a67048e2f3da8d10d057e52179e/atomic/src).
There is no native-data read, calculator result, selected tolerance or
approved change to the [readiness requirements](atom-to-bulk-readiness.md).
The [uncertainty framework](atomic-uncertainty.md) shows how to propagate
record errors into separate state, density and screening decisions.

## Three different questions

1. **Did each solve report success?** The final pseudo (PS) call returns an
   aggregate the caller does not test (`run_pseudo.f90:147–168`,
   `ascheqps_drv.f90:59–97`). The printed levels and columns cannot attest
   each `nstop`. If the claim requires those codes, direct observation is
   necessary. A known failure still stops C1.
2. **Do the printed states solve the intended equations to a stated accuracy?**
   This is the possible residual alternative in C1. It needs independent
   estimates for both the all-electron (AE) and PS problems, including the
   actual operator, boundary treatment, normalization and state identity.
   Reproducing the sign of an energy or a solver's update test is insufficient.
3. **Are these states consistent with the screening?** Even exact eigenvectors
   of one fixed operator need not regenerate its density or potential. Verify
   this separately for both calculations. A measured mismatch, missing evidence
   and an error interval too wide to decide are different outcomes.

### What can be recovered without an additional observation?

Assume authenticated input, build, complete output roles and the actual opened
UPF. Those are prerequisites, not facts established by these text files. Use
intervals in the original units; include arithmetic and parsing uncertainty in
addition to the illustrative nearest-format half units below.

- **Levels.** For the same valence label let $a,p$ be the AE and PS levels and
  $d=a-p$, all in Ry. At high verbosity the AE table prints $a$ to nine
  decimals in Ry; the PS table prints $d$ to eight, but its individual levels
  still have five (`write_results.f90:69–80,212–215`,
  `write_resultsps.f90:47–92`). Intersect the direct interval for $p$ with
  $I_a-I_d$ after bounding the native subtraction. Ignoring that arithmetic
  error, the latter has half-width $5.5\times10^{-9}$ Ry rather than
  $5\times10^{-6}$ Ry. This is a possible precision gain, not a solver
  accuracy or an independent second measurement. Reject empty intersections.
  Do not apply this pairing to unmatched core levels or low verbosity.
- **Radial data.** Both files print `f20.12` (`write_files.f90:30–40`).
  A half unit of $5\times10^{-13}$ per sample in its own units does not
  bound a derivative or a projected norm by itself. Use the authenticated
  grid and import conventions, not a new grid inferred from rounded radii.
  Resolve the phase of the AE copies and check all five AE and both PS
  occupied radial roles, not seven independent valence functions.
- **PS input potential.** If separately specified, `file_potscf` can supply
  the last pre-mixing screening difference $D=V_{new}-V_{in}$ and $V_{new}$
  (`run_pseudo.f90:81–130`). On the converged step the mixer leaves the
  input array unchanged (`dmixp.f90:60–80,174–187`, `vpack.f90:10–18`).
  Enclose $V_{in}=V_{new}-D$ with **absolute** errors from both fields and
  the operations, then restore the ionic term. Do not assume the final
  screened coefficients equal the bare UPF entries. Bind the radial
  augmentation and reproduce or enclose the `newd_at.f90:31–51` integrals
  on their actual endpoints. Without this optional stream a different
  independent enclosure of the input is needed.
- **AE input potential.** The AE charge and radial records constrain the
  output density, not the last input potential. `vx.pot` is not that
  potential (`write_results.f90:424–475`, `new_potential.f90:119–140`).
  For the scalar SCF, `scf.f90:38–77,88–107,128–147` builds the new potential
  from the last occupied columns. If it can be evaluated independently,
  the mixer gives a conditional way to bound the missing input, as follows.

Let $m$ be the active radial mesh length. If a justified upper bound $R$ in
Ry² covers the **true** mean squared difference of the two AE potential
arrays, then $\|V_{new}-V_{in}\|_\infty\le\sqrt{mR}$ in Ry. A converged
branch constrains the computed mean; include subtraction, dot product,
division and threshold uncertainties before using that constraint for $R$.
The rounded AE `final scf error` (`write_results.f90:220–221`) is not an
exact $R$. Do not substitute the PS `eps` (`write_resultsps.f90:133–134`).
Add the error of the independent $V_{new}$ evaluation. Even this bound may be too loose near the origin:
for fixed grid, componentwise potential error at most $b$ contributes at most
$256b/(24\,\Delta x\,r_1)$ to the first derivative sample in Ry/bohr by the
absolute row sum in `lschps.f90:734–761`. Here $\Delta x$ is the logarithmic
step and $r_1$ the positive first radius in bohr. This is a worst-case bound,
not an observed error; the derivative of a constant shift cancels.

## Conditions for a defensible residual

**PS equation.** Use one specified finite radial space, with quadrature and
units incorporated in its coordinates. To use a Hermitian generalized
representation $H u=E S u$, justify the connection to the actual radial
problem first. In `integrate_outward.f90:85–159` the nonlocal source contains
`ddd - e*qq`. Include the overlap once. `ascheqps.f90:130–170,221–229,267–305`
and `integrate_inward.f90:41–80` distinguish origin, matching, inward solution
and extrapolated tail. A central difference on the printed column alone
checks none of those boundaries. A different weak formulation needs a bound
on its difference from the intended equation and on any untested directions.

Here is one conditional error budget, **not** a claim that QE emits matrices.
Use dimensionless column coordinates, energies in Ry and a fixed energy zero.
Let hats denote estimates; bound errors in $u,H,S,E$ by $a,h,s,e$ respectively
in Euclidean, spectral, spectral and absolute norm. Write $M=\|\hat u\|_2+a$.
For $r=(H-ES)u$ and $\hat r=(\hat H-\hat E\hat S)\hat u$,

$$
\|r-\hat r\|_2 \le
\|\hat H-\hat E\hat S\|_2 a
+ [h+|\hat E|s+e(\|\hat S\|_2+s)]M.
$$

This follows by applying the estimated operator to the column error and the
operator error to the true column. If $S\succeq\mu I$ with verified $\mu>0$,
divide the resulting upper bound on $\|r\|_2$ by $\sqrt\mu$ to bound
$\|S^{-1/2}r\|_2$. Include evaluation and representation errors in the
appropriate norms. Require resolved normalization. For an $S$-unit column,
if every unwanted eigenvalue is at least $g>0$ Ry from $E$, its $S$-norm
component outside the identified target subspace is at most
$\|S^{-1/2}r\|_2/g$ by expansion in generalized eigenvectors. This needs an
independent separation bound, not just spacings between the printed levels.
Without it a small residual need not identify the requested radial direction.

**AE equation.** The scalar-relativistic coefficients depend on energy,
potential and its derivative. The solver matches inward and outward solutions,
normalizes through `nin` and zeroes subsequent samples
(`lschps.f90:84–104,128–175,192–275`). Qualify the energy-dependent residual,
regular origin, matching and outer boundary independently, including the
unprinted derivatives and cutoff uncertainty. A run of printed zeros does
not identify an exact boundary. Do not transfer the linear PS gap bound to
this nonlinear equation without a stability result.

**Screening.** Distinguish the final PS columns $U_f$ from the occupied
columns $U_o$ used for the last density. `run_pseudo.f90:81–90,147–168` does
not repeat the density update after the final solve. For the screening map
$W$ and augmented valence density $\rho$, check both the change in density
and the consistency of $W[\rho(U_f)]$ with the input screening. For example,
at fixed grid in a common potential norm,

$$
\|W[\rho(U_f)]-V_{in}\| \le
\|W[\rho(U_f)]-V_{new}\| + \|D\|.
$$

Use the same zero and include reconstruction errors. A bound on this sum
cannot be inverted into a density bound without further assumptions. The last
PS iteration file does not expose $U_o$ or $\rho(U_o)$. One would need a
separate bound on their effect or direct observations. The [augmented-density
bound](atomic-density-bound.md) shows how a cross-overlap or residual evidence
from both calls could constrain the change. Rebuilding the charge from $U_f$
and calling it the old density would assume the required result.
Include the projector contributions to the density, core correction in
exchange and correlation, radial gradients and threshold branches
(`chargeps.f90:44–102`, `new_potential.f90:46–110`,
`vxcgc.f90:103–123,184–195,226–244`). A stock potential difference is not
an independent evaluation of this map. Check AE screening with the AE density
and nuclear term instead; do not add the PS core correction to it.

## Discriminating controls and decision

These examples use invented quantities, not silicon data or acceptance limits.

- At high verbosity let the AE center be `-0.200000004` and the AE-minus-PS
  center `-0.00000001` Ry. The inferred PS center `-0.199999994` Ry is
  compatible with `-0.20000` but not `-0.19999` in the five-decimal field.
- On a four-entry synthetic potential grid take differences `(2,0,0,0)` Ry.
  The mean square is 1 Ry², but the largest difference is 2 Ry. Using the
  root mean square as a pointwise bound would fail this equality case.
- For $S=\operatorname{diag}(4,1)$ and $H=\operatorname{diag}(0,2)$ Ry,
  $u=(2/5,3/5)$ is $S$-unit. At $E=0$ the dual residual is $6/5$ Ry and
  the unwanted component has $S$-norm $3/5$, saturating the gap bound.
- Let $p=|u_1|^2$ for a Euclidean unit vector and
  $H(p)=\operatorname{diag}(p,1-p)$ Ry. At input $p=0$, $u=(1,0)$ solves
  the zero-energy equation exactly but returns $p=1$. The fixed-operator
  test passes while the density update fails.

**Recommendation:** first test a paper specification for the independent
bounds with synthetic rounded records. Require a prospectively justified
accuracy for the intended use and a separate error allocation for each
check. If a necessary interval cannot be resolved, identify the missing
observation instead of relaxing the comparison. Candidate observations are
per-call and per-state status, actual AE and PS potentials, screened PS
coefficients, pre-final occupied density and the matching or boundary data
needed by the verifier. Review the smallest sufficient subset with the
provider before considering any instrumentation. Even observed success codes
would not replace metric, density, state or uncertainty checks.

Project Koios Simulations owns native observation and parsing; KSD owns the
comparison and interpretation. No solver is implemented here. V remains
unverified, its use in a dimer is blocked, and neither the optional empty
channel nor the [bulk protocol](../research-protocol/README.md) changes.
