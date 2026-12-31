# Diamond symmetry reconstruction: synthetic method

Can the same rank loss occur with and without a symmetry-sector mismatch?
**Yes.** The inversion examples below distinguish those cases by reconstructing
both actions independently of the overlap. They do not assign a cause to either
[historical silicon failure](../../../controls/orbital-evidence.md).

[DiamondSymmetryReconstruction](diamond.py) is a calculation-local prototype for
one complex-linear operation on a scalar fiber. It neither reads native data nor
implements the package's [reserved sewing categories](../../../../../../docs/architecture/v3/ksdft2effmass/sewing/index.md).
It does not perform CSD2, choose a successor or change the
[controlling protocol](../../../research-protocol/controlled-reduction-protocol-hopping-first.tex).

## Plane waves and phase convention

Use fractional direct coordinates $x$, a rational primitive reciprocal point $q$
and integer Miller labels $m$. For an active operation $g:x\mapsto Mx+t$, act on
scalar functions by pullback along the inverse. For $Q=M^{-\mathsf T}$, require
$w=Qq-q$ integral. On $e_m(x)=\exp(2\pi i(q+m)\cdot x)$ the action is

$$
U_g e_m=\exp[-2\pi i(q+m')\cdot t]e_{m'},\qquad m'=Qm+w.
$$

`plane_wave_action` uses the [diamond operation inventory](../point_inventory.py)
with $t=0$ or $(1,1,1)/4$. It checks the stabilizer exactly and rejects duplicate
labels or missing images. The inventory supplies invertible rotations; a closed
finite list therefore gives a permutation. Reduce the phase modulo one before
binary64 evaluation. At $q=(1/2,0,0)$ the translated inversion swaps $0$ and
$-e_1$ (here $e_1$ denotes a coordinate vector) with phases $\exp(\pm i\pi/4)$.
Dropping the reciprocal shift or using the source label changes this test.

## Independent restrictions

Supply a positive Hermitian metric $S$, an $S$-orthonormal parent frame $\Psi$,
raw trial coefficients $C$ and orthonormal retained coefficients $W$ in that
parent frame. All arrays are dimensionless. For ultrasoft data, $S$ would include
projector augmentation. The synthetic examples supply $S=I+3vv^\dagger$ for a
unit vector $v$, including a complex case. This checks metric handling, **not**
construction of the physical metric. In the [S30 convention](../../../protocol/input-records/source-associations.md),
$C=AT^\dagger$ and $W=U_{\rm dis}U$ after checking band order and packing.
AMN already contains the ultrasoft overlap. The raw comparison is $B=W^\dagger C$.

`execute` checks $U_g^\dagger S U_g=S$, $\Psi^\dagger S\Psi=I$ and
$W^\dagger W=I$. Factor $S=L^\dagger L$ and use a thin QR decomposition
$C=FR$. For each $X$ in $\{\Psi,\Psi F,\Psi W\}$ form

$$
D_X=(LX)^\dagger(LU_g X),\qquad
\ell_X=\|LU_gX-LXD_X\|_F.
$$

Check leakage **in the ambient space** and check $D_X^\dagger D_X=I$. A square
compression alone is not a representation. In particular, a parent band cutoff
can remove a symmetry partner. No polar correction or pointwise completion is
applied. Recover the actions in the original coordinates by solving
$R D_C=D_{\Psi F}R$ and setting $D_W=D_{\Psi W}$. Then check

$$
D_W^\dagger B D_C=B.
$$

The raw action preserves $C^\dagger C$, not necessarily the Euclidean metric.
QR never changes the comparison overlap or supplies a new rank criterion.
The returned matrices are immutable rows; there is no inferred irrep label.

This prototype uses finite complex128 arrays. It rejects non-Hermitian metrics
and requires the smallest metric eigenvalue and trial singular value each to
exceed $\sqrt{\epsilon_{64}}$ times the respective largest value. These are
conditioning guards for the synthetic factorizations, **not** a test on $B$.
The caller supplies one dimensionless residual limit. Checks use absolute
Frobenius norms except that the metric defect is divided by $\lambda_{\min}(S)$
to bound the orthonormal-coordinate defect in exact arithmetic. Failed checks,
nonfinite results or failed factorizations stop the diagnostic. No native error
budget or certified eigensolver bound is implied.

## Discriminating examples

In an orthonormal parent basis of inversion signs $(+,-,+,-)$, use raw trials
$2e_1,e_1+i e_2$. Inversion takes the second trial to the first minus the
second. Both retained frames below have the **same** raw overlap
$B=\left(\begin{smallmatrix}2&1\\0&0\end{smallmatrix}\right)$:

| Retained columns | Retained signs | Rank ceiling from symmetry | Actual rank |
|---|---|---:|---:|
| $e_1,e_3$ | $+,+$ | 1 | 1 |
| $e_1,e_4$ | $+,-$ | 2 | 1 |

For inversion, $P_\pm=(I\pm D)/2$. The maximum possible rank of an intertwining
overlap is the sum, over signs, of the smaller trial and retained dimensions.
In the first row an odd partner is absent. In the second, the odd directions
are present but orthogonal. The aligned control $e_1,e_2$ has rank two.
The [sector tests](../tests/symmetry/diamond/test__DiamondSymmetryReconstruction__execute__inversion_sectors.py)
check the two projectors, including orthogonality in the raw trial Gram metric.
A ten-column control repeats the distinction in a synthetic twelve-state parent.
Replacing the last odd vector by an unused even or odd direction gives identical
rank-nine overlaps. The retained inversion traces are respectively two and zero,
while the trial trace is zero. Only the first replacement changes multiplicities.

The [ordered-product tests](../tests/symmetry/diamond/test__DiamondSymmetryReconstruction__execute__little_group_law.py)
compare all $48^2$ products at synthetic Γ and $6^2$ at synthetic $(0,1/3,0)$
with Cartesian rotation products. At Γ a lattice translation has phase one;
the six chosen representatives at the second point have zero translation.
In general a product differing from its representative by a translation $a$
requires the factor $\exp(-2\pi i q\cdot a)$. Do not generalize these two
ordinary multiplication tables to arbitrary zone-boundary points.

## Before any native application

The [retained assessment](../../../controls/orbital-evidence.md) still applies.
A separate native design would have to bind the provider's wavefunction order,
phases, exact operation conventions, metric and uncertainty model. Do not replace
printed coordinates with these rational fixtures, equate lattice symmetries with
electronic symmetries, or infer radial multiplicity from the angular label alone.
Require independent authentication of the group law, character data, projectors,
closure and intertwining residuals before any sector claim. A failure of closure
is not a finding of mismatched irreps. The original raw S110 gate remains blocked.
