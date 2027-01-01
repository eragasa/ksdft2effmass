# Bounding the change in the occupied ultrasoft radial density

**The density check can use a bound instead of a second orbital file, but
not the final residual alone.** For unit states at fixed metric and density
map, each occupied channel contributes at most its occupation times a map
sensitivity times the distance between the earlier and final orbital projectors.
This dependence can be linear even when the two densities are nonnegative
and have the same integral. The quadratic relation in the [two-bin experiment](https://github.com/eragasa/ksdft2effmass/blob/3c2ee67f5a82a50cd76af796fbf6983d0e2739da/calculations/Si/bulk/controls/atomic-rounded-records.md)
is special to that model and choice of final state.

This is a conditional finite-dimensional result for [C1 V](atomic-reference.md),
not a measured Si bound. It addresses one part of the [residual assessment](atomic-residual-feasibility.md):
the change in the pseudo (PS) valence density between two calls in **one**
attempt. It does not compare all-electron and PS functions or two different
pseudopotentials.

## Which density changes?

References are to [QE 7.5](https://github.com/QEF/q-e/tree/770a0b2d12928a67048e2f3da8d10d057e52179e),
relative to `atomic/src/` except for the root-relative `upflib/` path.
For the proposed one-spin, non-PAW ultrasoft test, let $o$ denote the
occupied solve used by `chargeps` on the last converged iteration. Let $f$ denote the subsequent
all-state solve, which does not repeat that density update
(`run_pseudo.f90:81–90,147–168`). The quantity for $f$ is what those final
columns would produce under the same density map, not a second observed QE
density. The two radial channels $a=3s,3p$ have occupations $n_a=2,2$.
Do not multiply by another spin or angular degeneracy.

- `chargeps.f90:44–102` forms a radial density per $dr$: squared samples plus
  a quadratic form in matching projector contractions. For the proposed
  `q_with_l` branch, use the full ordered monopole block of `qvanl(:,:,:,0)`
  for matching projectors, including both off-diagonal orders. Do not infer
  values for unused entries: the multipole loop in `import_upf.f90:97–146`
  starts at $|l_1-l_2|$. This radial function is distinct from the integrated
  `qq` in `normalize.f90:39–79`.
- Bind each contraction to the effective grid, angular and $j$ match,
  `ikk` endpoint and small-radius power. At fixed distinct positive radii the
  divided differences in `upflib/radial_grids.f90:398–422` are linear in the
  samples. So are the small-radius and logarithmic Simpson contributions in
  `int_0_inf_dr.f90:29–53`. This permits a linear contraction map in exact
  arithmetic. It does not certify its conditioning or positive quadrature.
- `new_potential.f90:47–106` uses the charge for Hartree and converts the
  radial samples to volume density for exchange and correlation, with core
  and gradient terms. Do not add the nonlinear core to the four valence
  electrons or include another $4\pi r^2$ in the radial comparison.

Fix a common finite coordinate space **within each channel**, its radial
boundary convention and a verified Hermitian metric $S\succ0$. Suppress the
channel index temporarily. Write $R_i u$ for the radial sample at grid row
$i$ and $Bu$ for the column of projector contractions, with dimensionless
state coordinates $u$. Let $Q_i$ be the Hermitian radial augmentation matrix
in those projector coordinates. The metric uses the plain radial norm and
$B^\dagger q B$ with integrated $q$; do not substitute $q$ for $Q_i$.
The scalar QE columns are real; daggers allow the same argument in complex
coordinates. For an $S$-unit state set

$$
x=S^{1/2}u,\quad P=xx^\dagger,\quad
L_i=R_i S^{-1/2},\quad C=B S^{-1/2},\quad
M_i=L_i^\dagger L_i+C^\dagger Q_i C.
$$

Then $\operatorname{tr}(M_i P)=|R_i u|^2+(Bu)^\dagger Q_i(Bu)$ in inverse
bohr per unit occupation. With channel labels restored, the density at call
$t\in\{o,f\}$ is $\rho_{t,i}=\sum_a n_a\operatorname{tr}(M_{a,i}P_{a,t})$.
This requires the same imported maps for both calls. Screening can change
the state without changing the density map.

## A phase-independent bound

Choose positive comparison weights $w_i$ in bohr and define
$\|v\|_{1,w}=\sum_i w_i|v_i|$. This measures a discrete absolute change in
electron count units, not the absolute value of the net charge change. It is
not automatically a continuum integral or the solver's integration rule.
For one channel let

$$
d=\|P_f-P_o\|_2=\sqrt{1-|x_o^\dagger x_f|^2},\qquad
K=\max_{\sigma_i=\pm1}\operatorname{diam}\!\left(\sum_i w_i\sigma_i M_i\right),
$$

where $\|\cdot\|_2$ is the spectral norm for matrices and $\operatorname{diam}$
is the largest minus the smallest eigenvalue. Both $d$ and $K$ are dimensionless.
Then

$$
\boxed{\|\rho_f-\rho_o\|_{1,w}\le\sum_a n_a K_a d_a.}
$$

To see this, the difference of the two unit projectors is traceless, has
rank at most two and has squared Frobenius norm $2(1-|x_o^\dagger x_f|^2)$.
If nonzero it has eigenvalues $d,-d$ on its range. Its trace against any
Hermitian $A$ is therefore $d$ times a difference of two Rayleigh quotients,
bounded in magnitude by $d\operatorname{diam}(A)$. Choose signs to realize
the weighted absolute sum and apply the triangle inequality across channels.
For an unrestricted single channel the constant is sharp: take the two
extreme eigenvectors of a maximizing signed sum when $K>0$. This need not
be an admissible pair of physical solutions.

Do **not** enumerate signs on a production grid. Two sufficient upper bounds
are

$$
K\le\sum_i w_i\operatorname{diam}(M_i),\qquad
K\le 2\left\|\sum_i w_i L_i^\dagger L_i+
 C^\dagger\left(\sum_i w_i |Q_i|\right)C\right\|_2,
$$

with $|Q_i|$ formed by taking absolute **eigenvalues**. The first follows
by bounding each Rayleigh difference separately. For the second, the positive
matrix inside the norm bounds every signed sum from above and its negative
bounds it from below, since $-|Q_i|\preceq Q_i\preceq |Q_i|$. Pointwise the
same proof gives $|\rho_{f,i}-\rho_{o,i}|\le\sum_a n_a d_a\operatorname{diam}(M_{a,i})$.
If every $M_i\succeq0$ and $\sum_i w_i M_i=I$, then $K\le2$. Neither condition
follows from $S\succ0$ or nonnegative samples on the two tested states.

## What could supply the state distances?

**Direct route.** A lower bound $c\in[0,1]$ on the absolute normalized
cross-overlap in the same $S$ gives $d\le\sqrt{1-c^2}$. This does not need
an eigenvalue gap. It requires evidence about both calls. It is insensitive
to independent orbital signs and cannot qualify a signed dimer trial.

**Residual route.** For the channel in question, suppose both calls admit
Hermitian finite operators $H_t$ in the same coordinates, metric and energy
zero. In the whitened space take a **common Hermitian reference** $A_*$ with
one identified target eigenline and define

$$
A_t=S^{-1/2}H_t S^{-1/2},\quad
\|(A_t-E_t I)x_t\|_2\le\eta_t,\quad \|A_t-A_*\|_2\le b_t.
$$

Let $g_t>0$ bound from below the distance from $E_t$ to the spectrum of $A_*$
on the orthogonal complement of that eigenline. All three bounds are in Ry.
Then

$$
d\le\min\left(1,\frac{\eta_o+b_o}{g_o}+\frac{\eta_f+b_f}{g_f}\right).
$$

Indeed the residual against $A_*$ is at most $\eta_t+b_t$. Expanding in its
orthonormal eigenbasis bounds the component outside the line by this residual divided by
$g_t$. That component's norm equals the distance to the line projector; add
the two distances. A common higher-rank subspace does not identify a line
within it. Orthogonal states in a degenerate eigenspace can both have zero
residual and $d=1$.

Even separate simple eigenvalues are insufficient if the operators change.
For $A_o=\operatorname{diag}(0,1)$ and $A_f=\operatorname{diag}(1,0)$ in Ry,
the respective zero-energy states have zero residual, gap 1 Ry to each
operator's other level and $d=1$. Taking $A_*=A_o$ charges 1 Ry to $b_f$.

The reference may be one of the two operators if justified. Do not set
$b_o=b_f=0$ from mixer convergence: the local term is subtracted and restored
and `newd_at` rebuilds screened coefficients before the final call
(`run_pseudo.f90:89–130`, `dmixp.f90:60–80`, `newd_at.f90:31–51`). Bound
any change, including arithmetic. The [writer audit](atomic-output-audit.md)
does not supply a certified earlier residual, gap or cross-overlap.

## Norm defects and uncertainty in the map

For a resolved nonzero column let $m_t=u_t^\dagger S u_t$ and now form $P_t$
from $S^{1/2}u_t/\sqrt{m_t}$. The original density uses **$m_tP_t$**, not
$P_t$. If a nominal whitened map $\widehat M_i$ has
$\|M_{t,i}-\widehat M_i\|_2\le e_{t,i}$ in the common space, put
$J=\sum_i w_i\|\widehat M_i\|_2$, $F_t=\sum_i w_i e_{t,i}$ and use a verified
upper bound $\widehat K$ for the nominal map. Per unit occupation replace
$Kd$ by

$$
\min(m_o,m_f)\widehat K d + |m_f-m_o|J + m_oF_o+m_fF_f.
$$

Split the difference of the scaled projectors into their common mass times
$P_f-P_o$ and the excess mass on one projector. The map errors act on each
original mass. Enclose all terms, including $d$ for **unit** columns, and add
any density evaluation or serialization errors not yet counted.

For example, suppress $t,i$ and let $l,c,p$ bound the spectral norms of the
nominal $\widehat L,\widehat C,\widehat Q$. Let $\delta_L,\delta_C,\delta_Q$
bound the respective errors, including the effect of whitening. One admissible
$e$ is

$$
(2l+\delta_L)\delta_L + (2c+\delta_C)\delta_C p
+ (c+\delta_C)^2\delta_Q.
$$

Expand the two quadratic forms, first varying $L,C$ at fixed $\widehat Q$,
then varying $Q$ at the true $C$. If the exact map is shared, one can instead
bound its $K$ and $J$ directly and omit both map-error terms. A change of
metric requires an explicit common-space transport and error bound first.
Normalization warnings or unresolved positivity still stop C1; the split is
not a repair.

## Synthetic counterexample: a first-order change at fixed charge

Use two bins with unit weights, dimensionless bin charges and one channel.
Take $S=\operatorname{diag}(4,1)$, $B=S^{1/2}$, $R=B/\sqrt2$, $q=I/2$ and

$$
Q_1=\begin{pmatrix}0&k\\k&1/2\end{pmatrix},\qquad
Q_2=\begin{pmatrix}1/2&-k\\-k&0\end{pmatrix},\qquad k>0.
$$

Here $Q_1+Q_2=q$, $R^\dagger R+B^\dagger qB=S$, and $M_{1,2}=I/2\pm kX$
where $X$ exchanges the coordinates. For $x_o=(a,b)^T$, $x_f=(a,-b)^T$,
$a,b>0$, $a^2+b^2=1$, one has $d=2ab$. The two charges per unit occupation
are $1/2\pm kd$ and swap between calls. Their absolute change sums to $4kd$,
attaining $K d$ since $K=4k$. The ratio stays constant as $b\to0$.

For $k=1$, $a=40/41$, $b=9/41$, both charges are positive, yet $K=4$.
With occupation two the change is $5760/1681$ electrons, not bounded by
$2n_a d$. For the common whitened operator $A_*=A_o=A_f=\operatorname{diag}(0,1)$
Ry and $E_o=E_f=0$, both residuals are $9/41$ Ry and both gaps are 1 Ry.
The residual route gives $d\le18/41$ versus the exact $720/1681$. These
numbers test the inequality, not a physical augmentation model or tolerance.

## Decision boundary

For a proposed maximum density change, a sufficiently small certified upper
bound can establish this check. An upper bound above the limit is inconclusive,
not evidence that the change exceeds the limit. Without earlier-state evidence
or a useful worst-case bound, seek an independently verifiable pre-final
augmented density or change bound rather than infer it from the final solve.
Keep solver status, state identity, charge normalization and screening
consistency separate. In particular this discrete estimate gives no PBE
potential bound without control of the volume conversion, gradients and
functional response. No provider change, native access, run or change to
[execution readiness](atom-to-bulk-readiness.md) follows.
