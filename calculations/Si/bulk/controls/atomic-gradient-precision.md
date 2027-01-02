# C1 V — binary64 errors in the near-origin cubic fit

**A large coefficient condition number is not an extrapolation error.** On
the historical S1 radii, one local binary64 evaluation of the raw normal
equations gave a maximum absolute error of about $1.07\times10^{-9}$ for
unit-scale sign probes. The error changed when only the order of accumulation
changed. Rescaling the coordinate reduced the maximum to about
$1.76\times10^{-14}$ in the original order. These are measured differences
for synthetic data and specific arithmetic, not bounds on a QE calculation.

## What is being compared?

Use the [S1 grid assessment](atomic-grid-sensitivity.md)
for the file identity and row selection. Only the declared S1 parent
`run/Si.pbe-n-rrkjus_psl.1.0.0.UPF` was used, through the
[storage resolver](../common_space/native_storage.py). The same regular,
non-aliased bytes were checked before decoding: 1,299,382 bytes, SHA-256
`ae3aefd0811f9499dbc4a72f1f9ae02ef4fc7f3568bf6f559b68668719c69e2b`.
The fit uses only `PP_R`. No evaluated densities or gradients were read.

[QE 7.5 `Modules/radial_gradients.f90`](https://github.com/QEF/q-e/blob/770a0b2d12928a67048e2f3da8d10d057e52179e/Modules/radial_gradients.f90#L87-L173)
selects five gradient values, forms degree-three normal equations, calls
`DGESV` and evaluates the polynomial at earlier radii. In the [one-spin
comparison](atomic-sensitivity.md), the fit sites are rows 13, 23, 32, 40,
47 in that order; the targets are rows 1–12, all one-based. The last four
fit searches use thresholds $r_{13}+k\times10^{-5}$ bohr for $k=1,2,3,4$.
The decimal and binary64 searches agreed. This experiment starts **after**
selection and the three-point derivatives. It isolates errors in fitting
and evaluating the five supplied numbers, not forming them.

Let $v(x)=(1,x,x^2,x^3)$ and let $X$ have rows $v(x_i)$ at the five fit
sites. For five values $g$, compare the predicted scalar at each target $t$
with

$$
f(t;g)=v(t)(X^TX)^{-1}X^Tg.
$$

Use radii in bohr as the raw numbers. The comparison coordinate is
$(x-c)/h$ with $c=(x_1+x_5)/2$ and $h=(x_5-x_1)/2$ using the first and
last **fit** radii. Use the same transformation at the targets. The space
of cubics is unchanged. The comparison is not a change to QE.

Use all 32 vectors in $\{-1,1\}^5$ and the five unit coordinate vectors as
supplied gradient values in one arbitrary common unit. Report absolute
errors in that unit, not relative errors near cancellations. One family
tests signed combinations; the other tests individual fitted weights. Do
not infer the binary64 result of a combination by summing computed basis
responses. These probes do not bound all floating-point inputs.

## Reference and arithmetic

- **Reference.** Use exact rational values of the decimal radii. At each
  target project the five degree-four Lagrange evaluation weights off the
  one-dimensional vector with entries $1/\prod_{j\ne i}(x_i-x_j)$, which
  annihilates cubics. This keeps the four polynomial moments and gives the
  unique evaluation row in the column space of $X$. Verify all moments
  exactly. A separate 100-decimal-digit QR calculation using `mpmath` agreed
  with all 60 weights to less than $10^{-80}$ absolute difference.
- **Binary64 normal equations.** Convert the decimal radii to binary64
  before any coordinate change. In each coordinate use powers
  $(1,x,x\cdot x,(x\cdot x)\cdot x)$. For every entry of $X^TX$ and
  $X^Tg$ accumulate the five binary64 products from zero, one addition at a
  time in the indicated order, using separate scalar multiplications and
  additions. Solve the four-by-four system with SciPy LAPACK `dgesv`.
- **Binary64 QR comparison.** Supply the same five-by-four design and a
  single right-hand side directly to SciPy LAPACK `dgels` without forming
  normal equations. For both methods evaluate the four coefficients by
  Horner's rule with separate binary64 multiplications and additions. Check
  solve status and finiteness. Compare exact dyadic values of the binary64
  outputs with the rational reference before rounding the discrepancies.
- **Environment.** Local arm64 macOS, Python 3.14.6, NumPy 2.5.1, SciPy
  1.18.1 (Accelerate), `mpmath` 1.3.0. The normal-equation path models the
  source algebra, not a Fortran build. In particular `fit_pol` spells the
  right-hand powers as exponentiation. Compiler rounding, contraction,
  optimization, library and linkage behavior have not been matched to QE.

## Results

Maximum absolute difference across all 12 targets and all probes in the
column, with sites in increasing order (1,776 scalar comparisons):

| Coordinates and solve | 32 sign probes | 5 unit probes |
|---|---:|---:|
| Raw, normal equations | $1.07465\times10^{-9}$ | $3.56616\times10^{-10}$ |
| Raw, QR | $2.32405\times10^{-12}$ | $8.23923\times10^{-13}$ |
| Rescaled, normal equations | $1.75774\times10^{-14}$ | $5.80659\times10^{-15}$ |
| Rescaled, QR | $2.36667\times10^{-14}$ | $8.57526\times10^{-15}$ |

For the raw normal equations the largest sign-probe difference occurred at
row 1 for $(-1,1,-1,-1,1)$ and its negative. The constant positive probe
gave only $1.30\times10^{-12}$ maximum difference. A constant-only check
would substantially understate the sensitivity in these examples. The
rescaled QR result did not uniformly improve on the rescaled normal equations.

### Where does the error enter?

For the raw normal equations compare five predictions in order: the exact
reference; the exact fit on dyadic input radii; the exact solution of the
**rounded** normal equations evaluated exactly at the dyadic targets; the
binary64 solution evaluated exactly at those targets; and finally the
binary64 evaluation. Use rational arithmetic for the two exact evaluations
of rounded data, checking the linear equations by substitution. Consecutive
signed differences sum to the total for each individual target and probe.

| Change | Maximum absolute contribution, 32 sign probes |
|---|---:|
| Decimal to binary64 radii | $1.26967\times10^{-14}$ |
| Formation of the normal matrix and right-hand side | $4.51723\times10^{-9}$ |
| Linear solve | $3.45884\times10^{-9}$ |
| Polynomial evaluation | $7.64757\times10^{-14}$ |

These maxima do not add to the observed maximum. For example, at row 1
with $(-1,1,1,-1,1)$ the formation and solve contributions were about
$+4.52\times10^{-9}$ and $-3.46\times10^{-9}$ respectively. They partially
cancel. That cancellation is not a budget for a different input.

### Order sensitivity

Repeat the two normal-equation comparisons for all $5!=120$ common
permutations of the five design rows and corresponding values, keeping the
coordinate transformation fixed. Each order represents the same exact
problem. For each, take the maximum absolute error over the 32 sign probes
and 12 targets. These 92,160 scalar comparisons include the original order.

| Coordinates | Smallest order maximum | Largest order maximum |
|---|---:|---:|
| Raw | $4.24935\times10^{-10}$ | $1.04690\times10^{-8}$ |
| Rescaled | $6.65249\times10^{-15}$ | $3.25485\times10^{-14}$ |

One order attaining the raw maximum was $(40,23,13,32,47)$, with the
correspondingly permuted values of the sign probe in the cancellation
example. This is a sensitivity test, not a claim that QE reorders its sums.

## Scope for C1 V

The extrapolation row gain controls perturbations of the **five inputs**
in exact arithmetic. The errors above concern **evaluation of that row**
for fixed probes. Neither is the error in a self-consistent potential.
The actual gradient and flux amplitudes, branch decisions, density-to-volume
conversion, differentiation, functional response and executable arithmetic
would still need separate evidence. Do not multiply these empirical maxima
by a guessed physical amplitude or use them as scientific tolerances.
[Qualification](atomic-qualification.md) remains open.
