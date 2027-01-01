# C3 — does a fixed Si₂ prediction survive added neighbors?

**Design only.** Hold one directed Si–Si bond fixed. Use the two signed
strengths from [C2](dimer-hopping.md) to predict its Cartesian $p$ block in
larger systems **without fitting to them**. Ask two questions separately:

1. Does the prediction still work when we measure the bond using only the
   original pair of site frames in the new electronic environment?
2. Does it work for the hopping in a basis orthogonalized over the entire
   cluster or lattice?

The answers can differ even at fixed density. Only the second measurement
supplies a block of a single orthonormal lattice model. Neither question tests
the full band structure. No dimer coefficients, cluster calculations, bulk
transfer results or acceptance thresholds are available from this design.

## Fix the prediction before measuring the recipient

Require the [C1 occupied reference](atomic-reference.md) and an independently
qualified C2 result at the target distance, including its state, isolation,
frame, uncertainty and two-center remainder check. Freeze the input and result
identities, eligible branches, comparison order, error budgets and exclusions
before inspecting recipient blocks. A failed dimer two-center test already
limits the hypothesis; do not replace its coefficients with a cluster optimum.

Use the historical [S1 ionic model](../protocol/decisions/atom-to-bulk-operator-reduction.md#what-the-same-pseudopotential-buys-us)
at every Si site, with the identical authenticated ultrasoft file, scalar PBE,
nonlinear core correction and no SOC. Do not mix with the prospective PseudoDojo
branch. The proposed primary comparison is neutral and spin-unpolarized, not a
claim about a free cluster's ground state. Use the same signed radial functions
and right-handed Cartesian axes everywhere. For the unit vector $n$ from A to B,
let $P=nn^{\mathsf T}$, $T=I_3-P$. The **only** prediction in eV is

$$
B_{\rm pred}(n)=u_d P+v_d T.
$$

Here $u_d,v_d$ are C2's real longitudinal and transverse strengths. Do not add
the dimer remainder, change phases, rescale by coordination or interpolate to
a new separation. The reverse is the adjoint. Record the achieved distance and
orientation for each comparison; budget rendering differences rather than
silently matching nominal coordinates.

## Change the environment in controlled steps

Use the [nominal S30 geometry](../protocol/input-records/source-associations.md#geometry-nominal-declaration-versus-executed-rendering)
with $a=5.469182093640207$ Å and $d_0=\sqrt3\,a/4$. In Cartesian units of
$a/4$, put A at $(0,0,0)$ and B at $(1,1,1)$ before translating the midpoint
to the box center. The four steps from an A-sublattice site are the sign triples
$(\pm1,\pm1,\pm1)$ with product $+1$; negate them on the B sublattice. Keep
all retained Si nuclei fixed. Relaxation, strain and the other C2 distances
would be separate studies.

**Local coordination.** Each endpoint has three possible additional neighbors.
The six labeled positions give $2^6=64$ subsets including the dimer and the
complete first environment. This is a geometry inventory, not 64 authorized
runs. Group by the ordered pair of central degrees $(z_A,z_B)$, each from 1 to
4. Compare additions of one specified neighbor to the same starting subset;
compare different arrangements at the same degrees too. For example, at
$(2,2)$ there are nine choices: three inversion-related pairs of added sites
and six other choices. Test site exchange and rotations on both the state and
block before identifying equivalent cases. Do not average away inequivalent
configurations or treat a multiplicity as a statistical weight. Adding an atom
also changes the surface and electron count. These are matched geometry
contrasts, not a causal estimate of an effect per neighbor.

**Outer size.** Let $X_j$ contain all diamond sites within $j$ graph steps of
either endpoint. Add whole frontiers, deduplicate sites by Cartesian integer
triple and include every nearest-neighbor edge between retained sites. These
counts are geometric checks, not electronic results. With $N$ sites and $E$
undirected edges there are $4N-2E$ missing neighbor directions.

| Cut | Si sites | Internal edges | Missing directions | Central degrees |
|---|---:|---:|---:|---|
| $X_0$ | 2 | 1 | 6 | (1,1) |
| $X_1$ | 8 | 7 | 18 | (4,4) |
| $X_2$ | 26 | 31 | 42 | (4,4) |
| $X_3$ | 56 | 73 | 78 | (4,4) |

Beyond the eight-site cut, changes cannot be attributed to an increase in
central nearest-neighbor count. Distinguish growth of the surrounding crystal
from increasing the vacuum at fixed cut. Repeat C2's independent isolation
and discretization checks for **each** size and surface; do not hold the box
fixed as the cluster grows.

**Surface shape.** From $X_2$, remove $(-2,-2,0)$ and its midpoint inverse
$(3,3,1)$, both of degree one. In a second copy remove $(-2,0,2)$ and its
inverse $(3,1,-1)$, both of degree two. Each cut keeps the same eight-site
interior and 24 sites overall, but the cuts have 38 and 42 missing directions,
respectively. Record connectivity and surface character. This tests shape,
not chemical termination.

**Termination.** At identical Si positions and size, compare the bare boundary
to a prospectively specified passivation of the outer surface. Repeat at more
than one size. That branch needs independent approval of species, potentials,
cap placement, charge, spin and basis. Check for collisions, unintended bonds
and cap states.
No cap model is selected here. Without a qualified second termination, label
termination sensitivity unresolved, not zero. A bare-cluster trend does not
establish an isolated coordination effect or a bulk limit.

**State controls.** A neutral bare $N$-site cut has $4N$ valence electrons.
Check applied and final occupations, frontier degeneracies, gaps, charge and
spin partitions, central and surface localization, and independent starts.
Track competing solutions and changes of symmetry. Across unequal system sizes
compare local observables or reduced densities in identified central frames,
not overlaps of full many-electron states with different electron counts.
A surface state crossing the frontier can change the occupied branch. Keep
spin-polarized solutions separate, never average them into the scalar parent.
If no matching branch or site identification is resolved, the corresponding
transfer comparison is undefined. Retain that outcome in the inventory.

## Measure the same electronic solution in two frames

For one recipient and branch, bind the same converged native $H,S$ to both
measurements. Require qualified actions on the trial columns as specified in
C2, not a list of occupied levels. For trial matrix $F$, define

$$
G=F^\dagger S F,\quad K=F^\dagger H F,\quad
\mathcal L(G,K)=G^{-1/2} K G^{-1/2}.
$$

Require resolved positive, well-conditioned $G$, Hermiticity and C2's action,
normalization and energy-shift checks. Use eV after explicit conversion. Write
$[\cdot]_{AB}$ for the three A $p$ rows and three B $p$ columns in that order.

- **Pair:** use just the eight central $s,p_x,p_y,p_z$ trials on A and B.
  Compute $B_{\rm pair}=[\mathcal L(G_{AB},K_{AB})]_{AB}$, where the arguments
  are the full eight-by-eight principal matrices **before** orthogonalization.
- **All sites:** use the four trials on every Si site, then take
  $B_{\rm all}=[\mathcal L(G,K)]_{AB}$. Keep the Si trial inventory identical
  across terminations; any inclusion of cap orbitals is another frame test.
  Check that restriction of raw $G,K$ reproduces the pair inputs. For the
  dimer the two measurements coincide.

Quantify site mixing as in C2. In the same native metric also compare the two
central orthonormal frames by their signed cross-Gram matrix and principal
angles. Retain both: angles cannot detect a sign reversal. Check localization,
site assignment, symmetry and phase transport independently of the desired
residual. If those checks allow the same coordinate labels, report
$B_{\rm all}-B_{\rm pair}$ as a **change of extraction convention** at fixed
operator. This compares entries with matched labels, not the underlying
operators on different subspaces. A pair measurement still includes the
recipient's screening and metric; it is not a calculation with the surrounding
nuclei removed.

## Take the periodic measurement in the correct order

Use a separately qualified two-site periodic recipient. Form Bloch sums of the
same localized trials in the [ordinary-cell gauge](../../../../docs/architecture/v3/ksdft2effmass/model_systems/slater_koster/numerics.md),
with positive phase $\exp(2\pi i q\cdot R)$ for integer primitive translation
$R$ and primitive reciprocal coordinates $q$. Use unitary finite-cell Fourier
normalization, so that the inverse coefficient at $R=0$ is the arithmetic mean
$\langle\cdot\rangle_q$ over a complete uniform Γ-origin grid. Undo any
full-center phases on **both** matrices before averaging. The central bond
joins A and B in the same cell. With the same energy zero across all $q$,

$$
\begin{aligned}
 B_{\rm pair}&=[\mathcal L(\langle G(q)\rangle_q,\langle K(q)\rangle_q)]_{AB},\\
 B_{\rm all}&=[\langle\mathcal L(G(q),K(q))\rangle_q]_{AB}.
\end{aligned}
$$

The first line restricts the raw real-space matrices to one cell. The second
orthogonalizes all translates: the Fourier transform diagonalizes translations,
so the positive inverse square root acts independently at each $q$. Averaging
and taking an inverse square root need not commute. Require positivity at every
point for the all-sites result; a positive mean alone is insufficient. A
constant shift $K(q)\mapsto K(q)+cG(q)$ leaves both blocks invariant. Do not
recenter individual points or use independently orthogonalized pairs as if
they formed one lattice basis.

For A in cell zero and B in cell $R$, extract the AB coefficient with inverse
phase $\exp(-2\pi i q\cdot R)$. For the pair calculation, construct the raw
matrices from AA and BB at zero, AB at $R$ and BA at $-R$. For all sites,
extract AB at $R$ after orthogonalization. Check all four first-neighbor
orientations and their reverses. A finite transform folds
translations congruent modulo the mesh; refine the coefficient mesh separately
from the SCF density mesh, cutoffs and trial representation. Check the two
orders against direct finite-supercell algebra for the same periodic operator.
Without a residual aliasing and discretization budget, state only a finite-mesh
result. This is not a prescription to Fourier-transform the historical
[ten-band spectra](c6-c12-provenance/) or identify unaligned Wannier blocks.

## Decide transfer without refitting

For each eligible block $B$ in either convention, apply C2's real Frobenius
projection to obtain $u,v,D=B-uP-vT$. Retain $D$ including imaginary and
antisymmetric entries. The [A2 decomposition](../protocol/decisions/atom-to-bulk-operator-reduction.md#a-discriminating-test-for-the-first-shell)
with the real inner product $\operatorname{Re}\operatorname{tr}(X^\dagger Y)$ gives

$$
\|B-B_{\rm pred}\|_F^2=(u-u_d)^2+2(v-v_d)^2+\|D\|_F^2.
$$

Report all three terms in eV². The first two measure strength changes; the
last is outside the stipulated two-center form even after a per-bond refit.
A small remainder alone is not transfer. Compare the signed matrices for each
matched change of neighbor, size, surface and frame. In particular,

$$
B_{\rm all}-B_{\rm pred}=(B_{\rm pair}-B_{\rm pred})+(B_{\rm all}-B_{\rm pair}).
$$

These terms can reinforce or cancel. Their squared norms do **not** in general
add like the three terms above. Keep the cross term when comparing squared
errors.

For each cut and frame report the change from the previous cut and the
remaining difference from the separately measured bulk block, not just the
error against the dimer. At fixed interior, take the difference between
terminations at each size. Compare these differences across sizes: a changing
termination effect can mimic or hide a size trend. Use the same labels and
branch checks for every contrast. Agreement between two successive cuts is
not a tail bound.

Freeze a tolerance $t$ in eV per declared comparison before measuring the
recipient. For observed Frobenius residual $r$ and a justified total error bound
$b$ in eV, pass if $r+b\le t$, fail if $r-b>t$, otherwise report inconclusive.
At fixed direction, add the recipient block bound to the dimer prediction bound
$\sqrt{b_u^2+2b_v^2}$ for simultaneous strength error bounds $b_u,b_v$.
Budget geometry, frame, isolation or mesh errors not already included. Shared
errors do not become independent with more bonds. Missing budgets leave the
decision inconclusive; a failed identity prerequisite precludes subtraction.

A claim covering a set of environments requires all predeclared members to
pass. One resolved failure contradicts that claim for its specified frame and
branch; missing members cannot be omitted to obtain a pass. Report the pair
and all-sites outcomes separately. If only the pair passes, transfer to the
lattice hopping is not established. If both fail, the comparison alone cannot
identify which part of screening, state change or boundary treatment caused it.

## Synthetic checks before any material study

- **Frame alone.** For one trial on each of A, B and C, use unit diagonal
  Gram with only $G_{AC}=G_{CA}=3/5$ off diagonal. Let the only nonzero energy
  entries be $K_{BC}=K_{CB}=1$ eV. The AB pair yields zero; the all-site result
  is $[(1+3/5)^{-1/2}-(1-3/5)^{-1/2}]/2=-\sqrt{5/32}$ eV. No change to $H$
  or $S$ is needed. Both answers must survive an energy-zero shift.
- **Periodic order.** In a two-cell scalar example take $G(0)=3I/2$,
  $G(1/2)=I/2$ and the same unit AB and BA hoppings in eV with zero diagonal
  in both $K$ matrices. Expect 1 eV for the pair and $4/3$ eV for all sites.
  A translation by two cells is indistinguishable from zero on that grid;
  a three-cell grid separates those two translations.
- **Boundary and decision.** Verify the cut counts by independent geometric
  enumeration. Exchange A and B and require the adjoint, not only equal norms.
  Use the [rotated A2 controls](../../../../python/tests/ksdft2effmass/model_systems/slater_koster/model/test__DiamondSp3sStarModel__two_center_hopping__pp_transfer_residual.py)
  to distinguish strength error from the remainder. Check both equality cases
  of the uncertainty rule and an unresolved member in an otherwise passing set.

Retain the complete schedule, site and bond maps, state and frame diagnostics,
raw and orthogonalized central blocks, uncertainty sources and failed attempts.
Require separate scientific, provider, resource, retention and execution review
before acquiring data. This auxiliary test neither changes the [controlling
protocol](../research-protocol/README.md) nor establishes a map into S110.
The original rank failure stands. CSD2 still blocks human CSD3 and dependent
stages; HF0–HF4 remain mandatory. Keep the C6 and C12 partitions unchanged,
the revealed 408-point parent data evaluation-only and the unopened 402-point
geometry and values out of design.
