# C1 V — radial sensitivities on the historical S1 silicon grid

**The integration endpoint matters even for this exact file.** All six
projectors specify row 829, but each has nonzero samples through row 848.
The first four quadrature weights include two negative entries. The largest
gradient row comes from near-origin extrapolation, not a three-point formula.
These are properties of the input and specified mathematical maps, not
observations of a running or historical atomic executable.

## Scope and identity

This read-only assessment uses one [S1 inventory](../simulations/evidence/sssp-1.3.0-pbe-efficiency-qe-7.5-accepted-s1-parent-scf-gamma-k10-c42/external-artifact-inventory.json)
entry, `run/Si.pbe-n-rrkjus_psl.1.0.0.UPF` in
`si-accepted-s1-parent-scf-gamma-k10-c42-20261031T070321Z`. Resolve the
recorded path only through the [pinned migration](../protocol/path-migrations/native-storage-001/)
using `SiliconNativeStorageMigration.retained().locate(recorded=...)`.
The canonical regular file had one link. Directory and file opens excluded
symlinks. Before parsing the same bytes, the read checked stable identity,
size **1,299,382 bytes** and SHA-256
`ae3aefd0811f9499dbc4a72f1f9ae02ef4fc7f3568bf6f559b68668719c69e2b`.
No saved-state copy, other occurrence or alternate pseudopotential was used.

The header identifies scalar Si PBE USPP, valence four, nonlinear core
correction, no SOC or PAW, UPF 2.0.1. The six projector labels in order
are $\ell=(0,0,1,1,2,2)$. The augmentation has `q_with_l=T`, `nqf=0`,
`nqlc=5`; all 34 expected `PP_QIJL` keys and packed indices matched.
Only the nine matching radial monopoles enter the coefficient study.
The model follows the [source assessment](atomic-sensitivity.md)
and [QE 7.5](https://github.com/QEF/q-e/tree/770a0b2d12928a67048e2f3da8d10d057e52179e)
(`upflib/read_upf_new.f90:249–279,372–402,475–502`,
`atomic/src/ld1_readin.f90:608–660`, `atomic/src/import_upf.f90:60–139`).
It assumes the indicated direct import of the relevant fields. It does not
verify actual opened bytes, imported arrays or a complete source path in QE.

Numbers below use one-based indices and the printed decimal tokens as exact
inputs to a real-arithmetic model. Reported results are rounded numerical
estimates, **not outward error bounds**. No solver, state, density, fitted
potential or approved physical tolerance enters them.

## Grid and integration

`PP_R` gives 1,141 positive, strictly increasing radii. The first, projector
endpoint and last radii are approximately $0.0000651344261110$,
$2.03590954598$ and $100.578917729$ bohr. Use the array, not the nominal
`rmax=100`. The inferred logarithmic step $a=\log(r_{1141}/r_1)/1140$
differs from $0.0125$ by about $-3.41\times10^{-19}$; the largest
$|\log(r_{i+1}/r_i)-a|$ is about $1.66\times10^{-15}$.

For endpoint $K$ and $p=2(\ell+1)$ combine the four origin weights with
logarithmic Simpson weights through $K$ (`atomic/src/int_0_inf_dr.f90:29–53`,
`upflib/radial_grids.f90:398–422`). For example, the origin weights $o_j$
solve four moment equations:

$$
\sum_{j=1}^4 o_j(r_j/r_1)^{p+k}=
\begin{cases}r_1/(p+k+1)&k=0,1,2,\\0&k=3.\end{cases}
$$

The zero reflects omission of the cubic term **from the integral**, not
from the fit. Both endpoints here are odd. Add $a r_i/3$ times
$1,4,2,4,\ldots,2,4,1$ to obtain $w_i^{K,p}$. The table reports the
signed sum and the uniform sample-error gain $\sum_i|w_i^{K,p}|$ in bohr.
The full-mesh $p=6$ row is a comparison, not an occupied d state.

| $p$ | Signed, 829 | Absolute, 829 | Signed, 1141 | Absolute, 1141 |
|---:|---:|---:|---:|---:|
| 2 | 2.03592697 | 9.54217403 | 100.57893517 | 108.08518222 |
| 4 | 2.03601924 | 7.07923017 | 100.57902744 | 105.62223836 |
| 6 | 2.03617813 | 5.85657087 | 100.57918632 | 104.39957907 |

Only rows 2 and 4 are negative in each case. For $p=2$ the first four
combined weights are about $(0.995788,-2.869981,2.757421,-0.883142)$ bohr.
Their cancellation explains why a signed sum is not a worst-case error gain.
These signed rules cannot serve unchanged as the positive weights in the
[direct density distance](atomic-observation-comparison.md#direct-comparison).
A plain diagonal form using them is not positive on unrestricted sample
vectors. This neither decides positivity for admissible radial functions nor
tests the augmented metric or a particular occupied Gram matrix.

## Projectors and screened coefficients

Define $B_{ji}=w_i^{829,p}\beta_{ij}$ on $1{:}829$ and zero elsewhere.
The first gain below is $\sum_i|B_{ji}|$ for uniform radial sample error,
in the [radial convention](atomic-reference.md#radial-comparison-and-the-bound-state-test)
with $u$ in inverse square-root bohr and contraction dimensionless. The last
column is the absolute row sum of the **difference** from a deliberately
incorrect operator using the full mesh, in the same units. This comparison
changes the endpoint weight at 829 from one to two Simpson units and adds
rows 830–848. All later beta samples are zero. It does not change the origin
weights.

| Projector | Channel | Gain (square-root bohr) | Difference gain (square-root bohr) |
|---:|---|---:|---:|
| 1 | s | 6.08989164 | 0.000678229 |
| 2 | s | 6.75452175 | 0.000687061 |
| 3 | p | 4.95406835 | 0.001270662 |
| 4 | p | 3.70715987 | 0.000861529 |
| 5 | d | 172.12698280 | 0.023636843 |
| 6 | d | 171.59710239 | 0.022966734 |

A difference gain multiplies a bound on the **sample amplitude**, not the
printing error, when estimating the effect of using the wrong operator.
No actual orbital discrepancy follows. The two largest gains belong to d
projectors, which do not contract with the occupied s or p columns under the
matching rule. For the four relevant projectors, a conditional per-sample
half unit of $5\times10^{-13}$ in `38f20.12` (`atomic/src/write_files.f90:30–40`)
would give display-only contributions of approximately
$(3.045,3.377,2.477,1.854)\times10^{-12}$ to the four absolute contraction
error budgets. This assumes correct nearest rounding, intact fields and
exact maps. It does not cover solver, import or arithmetic errors.

For the restored local potential in Ry, the dimensionless gains to entries
of `ddd` in Ry are $\sum_i|w_i^{829,p} Q_{i,jk}|$ with the actual radial
monopole, not integrated `qq` (`atomic/src/newd_at.f90:31–51`).

| Channel | First diagonal | Cross entry | Second diagonal |
|---|---:|---:|---:|
| s (1, 2) | 0.07899926 | 0.06780486 | 0.04195792 |
| p (3, 4) | 0.03148837 | 0.02712842 | 0.05669387 |
| d (5, 6) | 0.01624667 | 0.01627766 | 0.01633458 |

All nine monopoles vanish at and beyond 829, so extending the integral
would be invisible in this table. The beta rows detect an error the screened
rows cannot. The cross entry is for one matrix element, not twice that
value. An augmented density still requires both ordered products.

## Gradient selection and conditioning

Keep the all-electron `derV` stencil separate (`atomic/src/lschps.f90:734–761`).
At the first radius, its uniform potential-error gain $256/(24ar_1)$ is
approximately $1.31011\times10^7$ inverse bohr. For a bound on the root
mean square over all 1,141 samples, the gain is instead
$\sqrt{17960\cdot1141}/(24ar_1)\simeq2.31667\times10^8$ inverse bohr.
These multiply **different norms** in Ry. Neither is the gain from potential
to orbital error.

For the exchange-correlation gradient with `iflag=1` in `Modules/radial_gradients.f90:55–119,123–173`, use the
nearest left and right radii strictly more than $10^{-5}$ bohr away. Rows
13–1140 have both neighbors; 203–1140 use adjacent samples. Row 1141 is
assigned zero. Rows 1–12 use the fitted gradients at indices
**13, 23, 32, 40, 47**. Starting with row 13, select the first subsequent
row with radius strictly greater than $r_{13}+k\times10^{-5}$ bohr for
$k=1,2,3,4$ in order. Keep the reference at row 13, not at the last
selected row. The smallest distance to a neighbor-selection threshold was about $1.90\times10^{-8}$ bohr (201 to 202); for the four
additional fit selections it was $7.61\times10^{-8}$ bohr. A separate
binary64 comparison gave the same indices. This checks index sensitivity,
not the native arithmetic of the gradients.

For left and right spacings $l,r$, the three coefficients are $(-P,P-Q,Q)$,
$P=r/[l(l+r)]$, $Q=l/[r(l+r)]$. For an extrapolated row, first compute the
least-squares cubic weights on the five gradients, then **combine contributions
to each shared sample before taking absolute values**. The largest absolute
row sums are:

| Map | Direct rows | Extrapolated rows |
|---|---:|---:|
| Gradient of supplied values, inverse bohr | 131101.48 (202) | 971718.71 (1) |
| Gradient after division by $4\pi r_i^2$, inverse cubic bohr | $1.47962\times10^{12}$ (13) | $1.05983\times10^{13}$ (1) |

The second row acts on **radial** density errors. It is not a potential
error. The largest extrapolation gain on five already computed gradients
is 10.44851, at row 1. The fit and the composed map have different inputs.

For the design $X$ with rows $(1,r_i,r_i^2,r_i^3)$ at the five fit indices,
the spectral condition numbers depend strongly on the coordinates:

| Numerical coordinate | $\kappa_2(X)$ | $\kappa_2(X^TX)$ |
|---|---:|---:|
| Radius in bohr as in the source | $5.85053\times10^{14}$ | $3.42287\times10^{29}$ |
| Affine rescaling of the fit interval to $[-1,1]$ | 7.09532 | 50.34354 |

The second row is an independent mathematical evaluation, not a proposed
change to QE. The tabulated normal-matrix condition numbers are for the
exact products, not already rounded floating-point matrices. Both coordinates give the same extrapolation weights in exact
arithmetic. The raw normal equations are poorly scaled; the large condition
number is not a measured loss of digits in the evaluated gradients. Assess
actual rounding and residuals before claiming either accuracy or failure.

## Checks and limits

The origin moments were evaluated at 100 decimal digits and compared with
rational Lagrange coefficients and a separately evaluated logarithmic step.
For the endpoint contrast the origin cancels; a rational weighted sum times
$a$ checks each difference gain. Exact rational neighbor selection and
polynomial moments check the direct rows. For the extrapolation, project the
five-point degree-four evaluation row off the vector with entries
$1/\prod_{k\ne j}(r_j-r_k)$ on the five fit radii. This vector annihilates
cubics, giving a rational check of the minimum-norm cubic evaluation row.
Both high-precision designs agreed with those weights. Singular-value ratios
were checked against eigenvalues of Gram matrices formed from exact rational
entries. These checks concern the specified mathematical maps only.

No native import, precision target, executable qualification, state accuracy,
PBE response bound or change to [C1 readiness](atomic-qualification.md) follows.
