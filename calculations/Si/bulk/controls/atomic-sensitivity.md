# C1 V — which sensitivity coefficients follow from the QE source?

**The source fixes some amplification factors, not a precision requirement.**
For example, the all-electron potential derivative has an exact worst-case
factor for each row. The gradient used for exchange and correlation is a
different operation: its near-origin rows require the grid and a polynomial
fit. Neither factor bounds the change in an occupied state by itself.

This source assessment uses [QE 7.5](https://github.com/QEF/q-e/tree/770a0b2d12928a67048e2f3da8d10d057e52179e)
at `770a0b2d12928a67048e2f3da8d10d057e52179e`. Unprefixed Fortran paths below
are in `atomic/src/`. Use the single-process, one-spin, scalar-relativistic,
non-PAW PBE ultrasoft [occupied V proposal](atomic-reference.md). The formulas
describe real arithmetic on fixed inputs, not a verified executable. Numerical
values use bohr and Ry, with radial valence density in electrons per bohr.

| Evidence available | What can be established without solving an atom |
|---|---|
| Pinned source alone | Form and dimensionless gains of the derivative rows, endpoint rules, conditional stability of the Hartree linear system, gradient selection rules and the algebra coupling local and screened nonlocal terms. |
| Also authenticated input and a verified import map | Candidate grid-specific weights, projector and augmentation rows, Hartree and gradient matrices, branch margins for grid comparisons. No assertion about what a particular attempt actually imported. |
| Also verified state or enclosing domain | Bounds involving amplitudes, energies, turning points, denominators, actual functional branches and normalization. Without such evidence these are variables, not zero errors. |

The second and third rows are requirements, not work performed here. Keep the
[source-definedness](atomic-portability.md), [charge and grid](atomic-charge-grid.md)
and [observation](atomic-observation-requirements.md) requirements. In
particular, no bound excuses an undefined operand or substitutes for a solver
return. Add import, grid, arithmetic and branch-selection errors separately
when translating these fixed-data formulas into the [uncertainty budget](atomic-uncertainty.md).

## All-electron potential: use the norm actually available

Let $m\ge5$ be the mesh length, $r_i$ the strictly increasing positive radii
and $a>0$ the logarithmic step `grid%dx`. For the proposed non-SOC
import, check $a=\log(r_m/r_1)/(m-1)$ and the interior radii, not just the
endpoint relation (`import_upf.f90:60–93`). The scalar all-electron (AE)
call uses the full grid for `derV` (`scf.f90:38–68`, `lschps.f90:74–75,128–139,734–761`).
Define $G_i=a r_i\,\texttt{dv}(i)=c_i^T V/24$ in Ry. On the local five
samples in increasing order, the rows are:

| Row | $c_i$ | Sum of absolute values | Sum of squares |
|---|---|---:|---:|
| First | $(-50,96,-72,32,-6)$ | 256 | 17960 |
| Second | $(-6,-20,36,-12,2)$ | 76 | 1880 |
| Interior | $(2,-16,0,16,-2)$ | 36 | 520 |
| Penultimate, last | Negate and reverse the second, first respectively | 76, 256 | 1880, 17960 |

Each row annihilates a constant. For component errors $|\Delta V_j|\le b_j$,
use $\sum_j |c_{ij}|b_j/24$ for $|\Delta G_i|$. For a bound $R$ on the
**mean square** of that same vector difference over the full mesh in Ry²,
use $\|c_i\|_2\sqrt{mR}/24$ instead. Divide by $a r_i$ for the physical
derivative in Ry/bohr. Each bound is sharp given only its stated constraint:
choose matching signs or a vector proportional to the row, zero elsewhere.

Thus for the AE mixer difference alone, the first-row numerator factor is
$\sqrt{17960}$ rather than 256 if one uses the quadratic constraint directly
instead of first bounding every sample by $\sqrt{mR}$. This requires the
actual converging iteration and an upper enclosure of the real mean square,
including subtraction, dot product and display errors (`scf.f90:104–107,129–147`,
`vpack.f90:9–15`, `dmixp.f90:60–80`). Add the separate error of reconstructing
the new potential. Do not apply the mixer bound to an unrelated input or to
the final pseudo (PS) density.

### What the derivative multiplies

For one trial energy $E$ in the scalar loop write $t=V_i-E$,
$C=\texttt{fss}/4$ and $z=1-Ct$. Here `fss` is the squared reciprocal of
`cau_fact`. Use the applied speed-of-light parameter, not a commented literal (`ld1_readin.f90:95–99,200`,
`lschps.f90:84–100,126–175`). In the source's numerical units,

$$
\texttt{cf}=a^2[\ell(\ell+1)+r_i^2 t],\qquad
\texttt{frp}=-C G_i/z,\qquad
\texttt{fr}=-a^2r_i^2 C t^2+a C G_i/z.
$$

The explicit $1/(a r_i)$ in the derivative therefore cancels in these
coefficients. Do not use the largest raw derivative error as a state error.
Given $|t-\hat t|\le d$, $|G_i-\hat G_i|\le b$ and
$z_-=|1-C\hat t|-Cd>0$, set $\hat z=1-C\hat t$ and

$$
A=b/z_-+|\hat G_i|Cd/(|\hat z|z_-).
$$

Subtract the two quotients to bound the error in $G_i/z$ by $A$. The
absolute errors in `cf`, `frp`, `fr` are at most $a^2r_i^2d$, $CA$ and
$a^2r_i^2C(2|\hat t|+d)d+aCA$, respectively. Propagate the same potential
through both $t$ and $G_i$. A denominator interval touching zero stops this
argument. Cover the inward scan for the last `cf(i-1) <= 0 < cf(i)` crossing,
including all later candidates. A printed final level does not establish
intermediate energies, matching, node counts, `nin` or stability of the solve.

## Ultrasoft contractions: the endpoint belongs to the call

For `int_0_inf_dr.f90:29–53` let $K$ denote the supplied mesh argument,
$4\le K\le m$, and $p$ the supplied nonnegative `nst`. The routine reads four
samples even when the requested integral is short. For $K<4$ its argument
extent is insufficient; the upper-bound check alone cannot establish safety.
For $K\ge4$ the fixed-grid functional has weights $w_i^{K,p}$ in bohr:

- Interpolate $f_j/r_j^p$ for $j=1,\ldots,4$ by a cubic
  $\sum_{k=0}^3 b_k r^k$ (`upflib/radial_grids.f90:398–422`, `series`).
  The caller's first three slots correspond to $b_0,b_1,b_2$. Its origin
  contribution is $\sum_{k=0}^2 b_k r_1^{p+k+1}/(p+k+1)$. The cubic term
  affects the fit but is **not integrated**. This expression assumes exact
  squared radii; account for their formation in a numerical budget.
- Add $(a/3)(r_i f_i+4r_{i+1}f_{i+1}+r_{i+2}f_{i+2})$ for odd starts
  $1\le i\le K-2$. For even $K$ the last triple ends at $K-1$. Do not pad
  another interval or discard the fourth origin input when $K=4$.

The coefficient of $f_i$ in the sum is $w_i^{K,p}$; extend it by zero outside
$1{:}K$. For sample errors bounded by $d_i$ the sharp box bound is
$\sum_i|w_i^{K,p}|d_i$.
Combine both contributions **before** taking absolute values. These are not
necessarily positive comparison weights for the [density change](atomic-observation-comparison.md#direct-comparison).

For matching projector $j$ take $K_j=\texttt{ikk}(j)$, $p=2(\ell+1)$.
Here $\beta_{ij}$ is the radial projector sample and $Q_{i,jk}$ the radial
monopole at row $i$ for projector pair $(j,k)$, not the integrated `qq`.
`import_upf.f90:97–139` supplies the cutoff indices, projectors, bare
coefficients, integrated `qq` and radial augmentation. Two different rows
can then be budgeted without knowing a solved orbital:

| Fixed-data map | Coefficient of sample $i$ | What it controls |
|---|---|---|
| Orbital to projector contraction $j$ | $w_i^{K_j,p}\,\beta_{ij}$ | Error in the dimensionless contraction from radial sample errors. |
| Restored potential to screened coefficient $(j,k)$, $j\ge k$ | $w_i^{K_j,p}Q_{i,jk}$ | Error in `ddd(j,k)` in Ry from total local potential errors, for the selected matching monopole. |

Use each row's absolute sum for its uniform sample-error gain. For uncertain
row $L$ acting on $v$, add $\sum_i|\Delta L_i|(|\hat v_i|+d_i)$ to the
estimated-row bound for $|\Delta v_i|\le d_i$. The screened term also needs
the bare coefficient error. `newd_at.f90:31–51` computes the lower triangle
using the endpoint of the **outer loop index** and then copies the entry.
Neither a minimum cutoff nor a second integration in reverse order is prescribed.

On the converged non-PAW path, the signed pre-mixer difference and new
screening can constrain the input screening. Restore the ionic term and
propagate that same total potential through the local and `ddd` paths
(`run_pseudo.f90:80–130,147–165`, `dmixp.f90:60–80`, `ascheqps_drv.f90:74–97`).
The outward source uses `ddd - e*qq` and later uses endpoints limited by
`ik` for a separate linear system (`integrate_outward.f90:82–108,136–168`).
For one entry $D-Eq$ with $D$ from `ddd` and $q$ from `qq`, the absolute
error is bounded by $b_D+|\hat E|b_q+b_E(|\hat q|+b_q)$ for respective
absolute errors $b_D,b_q,b_E$. This is not an operator norm or a bound on
that system's inverse. Do not count overlap twice.

`normalize.f90:39–79` uses the full mesh for the plain square and `qq` for
the contraction products. `ascheqps.f90:231–257` instead uses `nstart` for
its inner plain integral. `chargeps.f90:44–102` needs both ordered radial
cross terms, even though the screened coefficients were mirrored. Its
negative-density test starts at row 2. Passing it does not bound row 1,
verify positivity of the metric or identify the earlier consumed density.

## Screening: a linear bound and a separate gradient problem

`new_potential.f90:47–106` calls `hartree(0,2,...)` on the radial charge,
then scales by `e2`. For the interior tridiagonal system in
`upflib/radial_grids.f90:291–387`, put $x=a^2/48$ and suppose $0<x\le1$.
The diagonal is $2+10x$ and the off-diagonal is $-(1-x)$. The first and
last interior diagonals each lose $(1-x)$ times the corresponding boundary
ratio $\sqrt{r_1/r_2}$ or $\sqrt{r_{m-1}/r_m}$, both below one. Thus every
row has diagonal dominance margin at least $12x$. At a largest-magnitude
component of $u$, $\|Au\|_\infty\ge12x\|u\|_\infty$ for this matrix $A$, hence

$$
\|A^{-1}\|_\infty\le 4/a^2.
$$

This bounds **only the interior solve** for the exact fixed matrix. To get a
Hartree potential error, first bound the transformed right-hand side including
the origin series and boundary correction. Include the solve residual, recover
both endpoints, divide by the square roots of the radii and apply `e2`.
A grid error changes the matrix as well as the right-hand side. This argument
does not establish a PBE response bound.

For the one-spin gradient correction both AE and PS callers actually pass
`iflag=1` (`scf.f90:106–107`, `run_pseudo.f90:85–87`, `new_potential.f90:10–11,101–103`).
`vxcgc.f90:103–128,184–195,226–244` applies `radial_gradient` twice: to
volume density including the applicable core contribution and later to a
functional-dependent flux. These are **not** `derV` rows.

1. At a fixed grid point the radial-to-volume density factor is
   $1/(4\pi r_i^2)$. Keep the PS nonlinear core correction in exchange and
   correlation, not in the valence Hartree input. The AE call supplies zero
   core correction and includes the nuclear potential separately.
2. `Modules/radial_gradients.f90:32–86` selects left and right spacings
   $l,r$ strictly larger than $\delta=10^{-5}$ bohr on the coarse branch.
   The row is $(-P,P-Q,Q)$ with $P=r/[l(l+r)]$, $Q=l/[r(l+r)]$.
   Its absolute sum is $2\max(P,Q)<2/\delta$ in inverse bohr. This applies
   only to rows with both neighbors, not the extrapolated origin. Rows
   without a right neighbor are assigned zero, not proven physically flat.
3. For the inner extrapolation (`Modules/radial_gradients.f90:87–119,123–173`),
   verify all five selected fit samples and the strict search comparisons.
   The work arrays start at zero; a missing selection is not a measured
   zero gradient. For rows $X_j=(1,r_j,r_j^2,r_j^3)$ at the fit radii and a
   target row $v$ of the same form, the exact full-rank extrapolation row
   is $v(X^TX)^{-1}X^T$. Compose with the selected gradient rows. Budget the
   actual normal-equation solve and its conditioning, not just this ideal row.
4. `vxcgc.f90:26–44,103,184–195` uses a one-spin local density test against
   $10^{-30}$ and passes `small, eps**2` (nominally $10^{-10},10^{-24}$) to
   the GGA threshold setter. These are not scientific tolerances. Identify
   the effective library, branch domains and derivatives before combining
   the two gradient applications, functional response and final radial scaling.

## Arithmetic controls and next evidence

Two small checks use invented inputs, not QE observations:

- For the origin functional alone take radii $(1,2,4,8)$ bohr, $p=2$ and
  numerical samples $f_i=r_i^5$. The fitted polynomial is $r^3$; the origin
  contribution is zero, not $1/6$. Adding the cubic integral changes the map.
- Use a translated, scaled coordinate with five fit points $1,2,3,4,5$ and
  target zero. The least-squares cubic row is $(16,-14,-4,11,-4)/5$.
  It reproduces powers zero through three and is orthogonal to the fourth
  difference $(1,-4,6,-4,1)$. Its absolute sum is $49/5$, not one. This
  illustrates amplification of gradient errors, not the gain for silicon.

The next input-dependent quantities are the audited radii, spacing and
endpoint selections, followed by the absolute row sums and fit conditioning.
They could be assessed from separately authorized authenticated inputs without
solving an atom. Actual branch choices, state-dependent errors and evidence of
what an executable consumed remain distinct [qualification requirements](atomic-qualification.md).
No native input was read for this source assessment, no calculator was run
and no readiness decision changes. A separate [binary64 fit study](atomic-gradient-precision.md)
uses authenticated S1 radii and invented gradient values to distinguish
conditioning from observed arithmetic differences.
