# C1 V — budgeting uncertainty in occupied states and density

**Can the proposed observations resolve a specified comparison?** Start with
one decision and work back to its inputs. A more precise earlier density
cannot compensate for an unresolved final column. Conversely, two densities
can agree without either state solving its radial equation. Keep separate
budgets for state accuracy, the change in density and screening consistency.

This is a conditional framework for [occupied V](atomic-reference.md) and the
[qualification checklist](atomic-qualification.md).
It selects no physical tolerance, weights, solver settings or observation
mechanism. No bound below has been qualified for silicon. The
[QE sensitivity assessment](atomic-sensitivity.md) separates source-level
coefficients from those requiring a grid, imported data or state evidence.

## What to record for each decision

- **Claim.** Fix the attempt, event, state, operator, space, basis, energy
  zero, units, norm and intended use. Distinguish a property of the discrete
  calculation from a statement about the continuum or another system.
- **Inputs.** Identify the actual data and dependencies of each estimate.
  Preserve native units and correlated fields. For instance, intersect
  compatible direct and difference-derived level intervals for the same
  label; do not average them as independent measurements. Follow the
  [writer audit](atomic-output-audit.md) and [rounding controls](atomic-rounded-records.md).
- **Bounds.** Record a justified absolute bound for each input and each
  evaluation step, its derivation, domain and evidence identity. Include
  observation effects if claiming equivalence to an unobserved computation.
  Keep shared inputs common. Propagate every occurrence in an expression,
  but do not add a propagated bound again as a separate source. No assumed
  statistical independence or cancellation. Missing bounds are not zero.
- **Decision.** For a nonnegative quantity enclosed by $[L,U]$ and a
  prospectively justified maximum $T$ in the same units, pass if $U\le T$,
  fail if $L>T$, otherwise leave unresolved. An upper bound alone can only
  pass or leave unresolved. Strict positivity and sign require separation
  from zero. Enclose arithmetic outward, including norms and spectral bounds.

Apply the [event and failure rules](atomic-observation-requirements.md) first.
An unknown call, undefined operand, changed input or unverified grid cannot
be repaired by enlarging a numerical allowance. A known failure remains a
failure. A missing status is not a large residual. Preserve [source coverage](atomic-portability.md)
and [charge and active-grid checks](atomic-charge-grid.md) separately.

## From printed states to state checks

Use one fixed, verified finite representation per angular channel. Hats
indicate estimates. Use dimensionless column coordinates, Euclidean vector
norms and induced spectral matrix norms. Map the printed radial samples
(in bohr$^{-1/2}$) into those coordinates with the correct grid and units.
For example, if $u=Fy$ for samples $y$, $\|y-\hat y\|\le d$ and
$\|F-\hat F\|\le f$, a column budget is
$a=\|\hat F\|d+f(\|\hat y\|+d)+a_{\rm eval}$, where the last term covers
application error. A samplewise half unit is not $a$. Bound omitted tails,
model and discretization effects separately; include them in a wider claim
only through an explicit comparison in a common space.

### Pseudo state, metric and residual

For a pseudo (PS) state let $\|u-\hat u\|\le a$, $M=\|\hat u\|+a$ and
$\|S-\hat S\|\le s$ for Hermitian overlap matrices. Require a verified
$\mu=\lambda_{\min}(\hat S)-s>0$ or another positive lower bound. Let
$\Lambda=\|\hat S\|+s$. Enclose the squared metric norm (mass)
$m=u^\dagger S u$ about
$\hat u^\dagger\hat S\hat u$ with radius

$$
b_m=\|\hat S\|(2\|\hat u\|+a)a+sM^2+b_{m,\rm eval}.
$$

Expand first in the column at fixed $\hat S$, then in the metric at $u$.
Check the defect from one **before** any normalization. For a second column
$v$ with error $c$ and $N=\|\hat v\|+c$, the cross term $u^\dagger S v$
has radius $\|\hat S\|(a\|\hat v\|+Mc)+sMN$ plus evaluation error around
$\hat u^\dagger\hat S\hat v$. Use these intervals for a signed real overlap
or for its squared modulus divided by the two positive masses. They are
not interchangeable. For several columns check the full Gram matrix, not
just its diagonal. Include integrated `qq` once in the PS metric.

To test $r=(H-ES)u$, first justify the [finite equation and boundaries](atomic-residual-feasibility.md#conditions-for-a-defensible-residual).
For Hermitian $H$ and $\hat H$, let $h,e$ bound the errors in $H,E$ in Ry.
For $\hat r$ computed from the estimated inputs, a radius in Ry is

$$
b_r=\|\hat H-\hat E\hat S\|a+
      (h+|\hat E|s+e\Lambda)M+b_{r,\rm eval}.
$$

Include ionic restoration and screened nonlocal coefficients in $h$. Do
not add a second overlap contribution if already included in a joint bound
on $H-ES$. Since $\mu I\preceq S\preceq\Lambda I$, the dual residual in Ry
satisfies

$$
\frac{\max(0,\|\hat r\|-b_r)}{\sqrt\Lambda}
\le \|S^{-1/2}r\| \le
\frac{\|\hat r\|+b_r}{\sqrt\mu}.
$$

For a residual per unit metric norm and $0<m_-\le m\le m_+$, divide the
lower endpoint by $\sqrt{m_+}$ and the upper by $\sqrt{m_-}$. This does not
repair a norm failure. A small residual bounds the off-target component with
additional information: for a unit column and certified separation $g>0$
in Ry between $E$ and every unwanted generalized eigenvalue, the off-target
metric **norm** is at most the unit-column dual residual divided by $g$.
Identify the target first and cover the uncertainty in $E$ when bounding $g$.

### All-electron state

The scalar-relativistic all-electron (AE) equation is energy dependent.
Specify an independent residual map $\mathcal R(x)$ including the origin,
matching and outer boundary conditions. Give each component a scale and
units before combining unlike defects. For input blocks $x_j$ (column,
level, potential, derivatives and boundary data), let $d_j$ bound the errors
in the declared block norms. If the map is continuously differentiable on a
convex neighborhood containing the input segment, with partial operator norms
bounded by $C_j$ throughout, the residual error is bounded by
$\sum_j C_j d_j+b_{\rm eval}$ by integration along the segment. The $C_j$
carry residual units per input unit. Bound derived potential gradients
from the same uncertain potential or jointly, not as fresh measurements.
Enclose all possible branches if matching indices or cutoffs can change;
otherwise stop. Neither these bounds nor a nonlinear state-stability result
are supplied by the linear PS analysis.

## From final columns to a two-sided density check

Compare the earlier augmented radial valence density actually consumed at
the converged PS update ($o$) with the density implied by the final columns
($f$). Do not normalize those columns for this comparison. At row $i$ write
$y_i$ for one channel's scalar sample and $z=Bu$ for its dimensionless
projector contractions. In inverse bohr the per-occupation contribution is
$|y_i|^2+z^\dagger Q_i z$. Use the ordered matching **radial** monopole
block $Q_i$, not integrated `qq`. Bound $B$ using the imported endpoints,
origin series and logarithmic quadrature. For $\|B-\hat B\|\le b_B$ take

$$
d_z=\|\hat B\|a+b_B M+b_{z,\rm eval}.
$$

For $|y_i-\hat y_i|\le d_i$ and $\|Q_i-\hat Q_i\|\le p_i$, the same
quadratic expansion as for the mass gives a row error bound

$$
E_i=(2|\hat y_i|+d_i)d_i+
\|\hat Q_i\|(2\|\hat z\|+d_z)d_z+p_i(\|\hat z\|+d_z)^2.
$$

For channels $\alpha\in\{3s,3p\}$ use occupations $n_{3s}=n_{3p}=2$.
Choose positive fixed weights $w_i$ in bohr, not necessarily the solver's
quadrature. Form the estimated total at each row **before** taking absolute
differences. With earlier row errors $o_i$ and final row evaluation errors
$f_i$ not yet charged, one conservative budget in electrons is

$$
b_o=\sum_i w_i o_i,\qquad
b_f=\sum_i w_i\Big(\sum_\alpha n_\alpha E_{\alpha,i}+f_i\Big).
$$

For $D=\sum_i w_i|\rho_{f,i}-\rho_{o,i}|$, require a computed $\widehat D$
with $\big|\widehat D-\sum_i w_i|\hat\rho_{f,i}-\hat\rho_{o,i}|\big|\le b_e$. Then
$D\in[\max(0,\widehat D-b),\widehat D+b]$ for $b=b_o+b_f+b_e$ by the
[direct comparison](atomic-observation-comparison.md#direct-comparison).
This calculation needs no spectral gap. Do not add the alternative
[orbital-distance bound](atomic-density-bound.md) to this direct error.
For a candidate maximum $T_D$, a pass requires
$b_o\le T_D-\widehat D-b_f-b_e$. If $b_f+b_e>T_D$, even a perfect earlier
observation and zero estimated change cannot certify a pass with this budget.
A loose bound is a reason to improve the evidence or analysis, not proof of
inadequate native precision.

**Screening is a different comparison.** In a common potential reference
and norm, enclose $\|W[\rho_f]-V_{\rm in,f}\|$ in Ry against the actual final
input screening. If $\|W[\rho_f]-\widehat W[\hat\rho_f]\|\le b_W$ and the
input error is at most $b_V$, use $b_W+b_V$ plus comparison arithmetic.
Bound the volume conversion, Hartree response, PS core correction in exchange
and correlation, gradients and functional branches. A density error in
electrons is not $b_W$ in Ry. Replaying only the earlier update cannot close
this check. Use the AE density and nuclear term separately for AE screening.

## Invented two-row budget

Take unit bohr weights and exact arithmetic. The s channel has sample
numbers $(x,y)=(0.30,0.80)$ in bohr$^{-1/2}$, dimensionless contraction
$x$ (the first sample times $\sqrt{1\,\mathrm{bohr}}$), radial augmentation
$(3,0)$ in inverse bohr and dimensionless integrated charge 3.
Its mass is $4x^2+y^2=1$ at the estimates. The p channel has exact samples
$(0,1)$ and no augmentation. Both occupations are two. The final total is
$(8x^2,2y^2+2)=(0.72,3.28)$ electrons per bohr. For an earlier estimate
$(0.80,3.20)$ the net change is zero but $\widehat D=0.16$ electrons.

Give each s sample an absolute error of at most $0.01$ in its units, using
the **same** $x$ in the contraction. Use the direct component bound
$d_z=0.01$ rather than the looser full-column bound. Keep maps exact.
Give each earlier row an error of at most $0.01$ electrons per bohr.
The final row error bounds are $8(2\cdot0.30+0.01)0.01=0.0488$ and
$2(2\cdot0.80+0.01)0.01=0.0322$ electrons per bohr. Thus $b_f=0.081$,
$b_o=0.020$, $b_e=0$, giving $[0.059,0.261]$ electrons. The s mass can
also vary: do not divide it out or charge a second mass error here.

Independently perturb each of the four uncertain numbers by $-0.01,0,+0.01$.
Across the 81 cases, the extreme changes are $0.0594$ and $0.2594$ electrons.
These are checks of the enclosure, not a choice of limit. This framework
provides neither a certified numerical backend nor a qualified radial
verifier. No change to [readiness](atom-to-bulk-readiness.md) follows.
