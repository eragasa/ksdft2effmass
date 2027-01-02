# Which rounded observations can decide a C1 check?

**Use the matched level fields and the signed screening difference before
requesting a new output.** Neither field answers the separate question of
whether the final occupied states regenerate the density used for screening.
For that question, a bound on the change in density could replace a second
set of orbital files. The bound itself would need independent verification.

These are five local arithmetic experiments on **209 invented cases**, not
Si results, native records, a reader test or a numerical qualification of
`ld1.x`. They follow the [output audit](atomic-output-audit.md) and the
[residual analysis](https://github.com/eragasa/ksdft2effmass/blob/7ceff627e39d6a22f8435fc1a89ac30a50da6f73/calculations/Si/bulk/controls/atomic-residual-feasibility.md).
Only the indicated field precisions and derivative row refer to
[QE 7.5 source](https://github.com/QEF/q-e/tree/770a0b2d12928a67048e2f3da8d10d057e52179e/atomic/src).
The matrices, grids, extra fields and decision thresholds are synthetic.

## How to reproduce the comparisons

In the PS controls, $H$ is Hermitian, $S$ is positive definite, $u$ is a
column in dimensionless coordinates and the dual residual at energy $E$ is
$\|S^{-1/2}(H-ES)u\|_2$ in Ry. All indices below are integers, inclusive
of both endpoints. The models are independent of one another.

Use exact rational values for the decimals below. For each case, compute the
exact nonnegative quantity $q$ first. Separately round the indicated observations
to nearest at $n$ decimal places. For a quantity $x$ with display $x_n$, use
the closed interval $I_n(x)=[x_n-10^{-n}/2,x_n+10^{-n}/2]$. None of the
inputs is a halfway tie. Subtract intervals by opposing endpoints, take absolute
values with lower endpoint zero if the interval crosses zero, and intersect
redundant constraints. An empty intersection rejects the record.

For each resulting enclosure $[l,h]$, check $l\le q\le h$. Count **pass**
if $h\le t$, **fail** if $l>t$, and **unresolved** otherwise. Each decisive
outcome must agree with the unrounded comparison $q\le t$. Count cases, not
distinct displays. The comparison may use the stated model but not the hidden
case index or a lookup in the generator grid. Only inputs not designated as
rounded or uncertain are exact. A constant generator value, such as the AE
level in experiment 1, is not thereby known exactly to the verifier.
A real budget must also include native arithmetic, import, solver, boundary,
representation and discretization errors. None is estimated by decimal rounding.

### 1. Energy precision: two displays can narrow a third

Let the all-electron (AE) level be $a=-0.200100000$ Ry. Set $p_0=-0.2$ Ry,
$p=p_0+2k\times10^{-9}$ Ry for integers $-24\le k\le24$, and $d=a-p$.
In the scalar pseudo (PS) example $S=4$, $H=4p_0$, $u=1/2$. The dual residual
$|S^{-1/2}(H-pS)u|=|p-p_0|$ has threshold $t=10^{-8}$ Ry.

Start with $I_5(p)\cap[I_5(a)-I_5(d)]$. Next intersect with $I_9(a)-I_8(d)$
from the matched high-verbosity fields (`write_results.f90:69–80,212–215`,
`write_resultsps.f90:47–92`). The latter has half-width $5.5\times10^{-9}$ Ry
here. Finally add a hypothetical direct $I_9(p)$.

| Fields available | Pass | Unresolved | Fail |
|---|---:|---:|---:|
| Five-decimal triplet | 0 | 49 | 0 |
| Also matched high-verbosity fields | 5 | 10 | 34 |
| Also direct nine-decimal PS field | 9 | 2 | 38 |
| Exact comparison | 11 | 0 | 38 |

For $k=3,7$ the high-verbosity difference reads `-0.00010001` Ry in both
cases, yet the residuals are $6\times10^{-9}$ and $14\times10^{-9}$ Ry.
At $k=\pm5$ even the extra direct interval straddles the threshold. Do not
infer failure from an unresolved comparison. As a separate malformed control,
replace the five-decimal PS display at $k=0$ by `-0.19999`. The intersection
with the matched high-verbosity constraint is empty.

### 2. Column precision: a small coordinate can dominate the residual

Use $S=\operatorname{diag}(4,1)$ and the real dimensionless column

$$
u(z)=\left(\frac{1-z^2}{2(1+z^2)},\frac{2z}{1+z^2}\right)^T,
\qquad u^T S u=1.
$$

Let $z=k\times10^{-14}$, $0\le k\le24$, $H=\operatorname{diag}(0,10^5)$ Ry,
$E=0$, $t=10^{-8}$ Ry. Round both coordinates; the dual residual is exactly
$10^5|u_2|$ Ry. This isolates column sensitivity with an exaggerated energy
scale, not an estimate of a radial kinetic operator. Twelve places mimic the
decimal count of `write_files.f90:30–40`, not a map from samples to coordinates.

| Coordinate decimals | Pass | Unresolved | Fail |
|---|---:|---:|---:|
| 12 | 0 | 25 | 0 |
| 13 | 3 | 5 | 17 |
| 14 | 5 | 1 | 19 |
| Exact comparison | 6 | 0 | 19 |

All 25 unit columns print as $(0.5,0)$ at twelve places. Even exact level,
metric and normalization information cannot separate $k=0$ from $k=24$ there.
Test the actual action on the column uncertainty before asking for more digits.

### 3. AE screening: one mean square loses the derivative information

On five synthetic points set $V_{new}=1$ Ry everywhere and
$D_i=V_{new,i}-V_{in,i}=\pm2\times10^{-8}$ Ry independently. All 32 sign
patterns have the same mean square $4\times10^{-16}$ Ry², even before
rounding the AE `final scf error`. Use the first derivative row from
`lschps.f90:734–761`, $c=(-50,96,-72,32,-6)$, logarithmic step $0.01$ and
first radius $0.01$ bohr. Since $\sum_i c_i=0$, the absolute derivative of
$V_{in}$ at this point is $q=|c^T D|/(0.0024\ \mathrm{bohr})$.
Set $t=10^{-3}$ Ry/bohr.

Even granting the common component magnitudes, the flat sign pattern gives
zero and signs matching $c$ attain $4/1875$ Ry/bohr. Without signs use the
whole interval between these extremes. Compare that with a hypothetical
observation of just $|c^T D|$ in Ry, rounded **before** division.

| Observation | Pass | Unresolved | Fail |
|---|---:|---:|---:|
| Common magnitudes only | 0 | 32 | 0 |
| Projected magnitude, 6 decimals | 12 | 8 | 12 |
| Projected magnitude, 7 decimals | 20 | 0 | 12 |
| Exact comparison | 20 | 0 | 12 |

A directional bound can be more useful than extra digits on a scalar mixing
error. This one row does not control the full energy-dependent AE problem.

### 4. PS screening: keep the signed difference and bound the coefficients

Take $V_{new}=1.25$ Ry, $D=\pm2.5\times10^{-8}$ Ry and ionic term $-1$ Ry.
The restored local potential is $V=V_{new}-D-1$ in Ry. Use $S=4$, $u=1/2$,
$E=-0.2$ Ry and one synthetic screened contribution $d_0+3V$, where
$d_0=-1.7999999$ Ry. Thus $H=V+(d_0+3V)$ and the dual residual is
$|V-0.249999975|$ in Ry. Set $t=10^{-10}$ Ry.

With only the common $D^2$ and new potential, both signs are possible. The
exact residuals are zero and $5\times10^{-8}$ Ry. For the optional signed
pair in `run_pseudo.f90:84–130`, model `e26.15` at these particular exponents
by $I_{14}(V_{new})$ and $I_{22}(D)$ (15 significant digits). The restored
interval has half-width $5\times10^{-15}+5\times10^{-23}$ Ry. It resolves
both cases, one pass and one fail. Now allow $d_0$ to vary by $10^{-6}$ Ry:
the signed residual before taking its magnitude widens by $2.5\times10^{-7}$ Ry
on each side. Both cases become unresolved again. The optional field can
resolve the local term without resolving the nonlocal action.

### 5. Density: equal screening need not identify the earlier orbitals

Reuse $S,u(z)$ from experiment 2. Let the earlier occupied column be
$u_o=u(k/100)$ for integers $0\le k\le100$ and the final column $u_f=u(0)$.
Define the two-bin density $\rho(u)=(4u_1^2,u_2^2)$ with unit total. Let the
screening depend **only** on that total, for example
$W[\rho]=(\rho_1+\rho_2-1)$ Ry. Take zero input screening. Every update and
the final screening agree exactly. This deliberately non-injective map is not
PBE. There is no assumption that both columns passed a solver test.

Use $H=\operatorname{diag}(0,g)$ with $g=1$ Ry and $E=0$. The final residual
vanishes. The earlier dual residual is $\eta=g|u_{o,2}|$. For the threshold
$t=0.01$ on the density change, the exact quantity is

$$
q=\|\rho(u_o)-\rho(u_f)\|_1=2\rho_2(u_o)=2(\eta/g)^2.
$$

With screening alone use $[0,2]$. For a measured bin or $\eta/g$, intersect
with $[0,1]$ before applying the increasing expressions above.

| Observation | Pass | Unresolved | Fail |
|---|---:|---:|---:|
| Exact screening and final column | 0 | 101 | 0 |
| Earlier second bin, 3 decimals | 4 | 0 | 97 |
| Earlier residual in Ry, 1 decimal | 3 | 5 | 93 |
| Earlier residual in Ry, 2 decimals | 4 | 0 | 97 |
| Exact comparison | 4 | 0 | 97 |

The equality uses this particular density, spectrum and exact final column.
For example, an independently certified $\eta\le0.05$ Ry would imply
$q\le0.005$ here. In C1 a residual-based substitute would instead need
state separation, a common operator or an operator-change bound, and a
stability estimate for the occupied **augmented** density including both
sets of state errors. The last PS update precedes the final solve
(`run_pseudo.f90:81–90,147–168`, `chargeps.f90:44–102`). Final status alone
does not bound the change.

## Implications for a provider discussion

1. For an assertion about solver success, ask for final per-state status
   tied to the call and emitted columns. No precision experiment recovers a
   missing return code. An observed failure still rejects the attempt.
2. For state accuracy, first propagate the existing field errors through the
   intended action. Seek more precise columns, actual AE input or screened PS
   coefficients only where a justified budget cannot otherwise be met.
3. For screening consistency, seek the pre-final augmented density or an
   independently checkable bound on its change. The final density must also
   be established. Do not infer either from a scalar SCF diagnostic.

The [observation comparison](atomic-observation-comparison.md) tests direct
density, overlap and residual checks on the same two-channel examples.
The [precision study](atomic-precision.md) varies several uncertainties together
to distinguish rounding limits from map uncertainty and missing branch evidence.

These examples distinguish missing information from inadequate precision;
they do not determine a minimal QE modification or approve any. Native
observation remains with Simulations. [C1 V](atomic-reference.md) remains
unverified; no change to [execution readiness](atom-to-bulk-readiness.md),
scientific gates or evidence status follows.
