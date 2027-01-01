# C2 — extracting a signed silicon dimer hopping block

**Proposed measurement, not a calculation.** At a specified Si–Si separation
and electronic state, can we determine the matrix element from each Cartesian
$p$ orbital on site B to each on site A? The first deliverable would be the
**directed $3\times3$ block in eV**, with its frame, uncertainty and full
remainder, not a fitted band splitting. A second, independent question is
whether two numbers extracted from it predict a crystal bond. This note designs
the first test and defines what [the transfer study](../protocol/decisions/atom-to-bulk-operator-reduction.md)
would receive. It reports no Si₂ levels, preferred spin or equilibrium distance.

## Why the sign needs a frame

Consider two real unit trials, one per site, with overlap $s$, $|s|<1$.
Let their Hamiltonian matrix have equal diagonal $e$ and off-diagonal $t$.
The symmetric and antisymmetric combinations have energies
$E_+=(e+t)/(1+s)$ and $E_-=(e-t)/(1-s)$. In the symmetrically orthogonalized
site frame the off-diagonal entry is

$$
\tau=\frac{E_+-E_-}{2}=\frac{t-es}{1-s^2}.
$$

A **sorted** spectrum gives only $2|\tau|$ as its splitting. Reversing one
trial's sign reverses both $s$ and $t$ and exchanges the combination labels.
Shifting the energy zero by $c$ changes $t$ to $t+cs$ but leaves $\tau$
unchanged. To infer $\tau$ this way from molecular levels requires equivalent
diagonals and a closed two-coordinate problem. In Si₂ the longitudinal $p$ and
$s$ orbitals can mix; do not pair molecular eigenvalues by eye. With global
Cartesian $p$ axes, inversion through the midpoint exchanges A and B **and**
reverses each $p$ orbital. The plus combination of like $p$ orbitals is odd.

## Fix geometry, state and isolation independently

1. **Geometry.** Use the [nominal S30 geometry](../protocol/input-records/source-associations.md#geometry-nominal-declaration-versus-executed-rendering)
   only to define a test distance $d_0=\sqrt{3}\,a/4$, $a=5.469182093640207$ Å.
   Propose $d/d_0=0.95,1,1.05$ as a local sensitivity study, not a fit or a
   relaxation. Place A and B at $C\mp dn/2$, respectively, about the center
   $C$ of a cubic box of side $L$; $n$ is the unit vector from A to B. Start with $+z$,
   repeat along $(1,1,1)/\sqrt3$ and exchange site labels. Record the rendered
   coordinates, cell, origin, units and actual distance. Budget differences
   from nominal geometry; a nearby point is not a substitute for the target.
2. **Ionic model.** Propose a neutral, fixed-ion QE `pw.x` SCF with eight
   valence electrons, scalar PBE, no SOC, and the same nonlinear-core ultrasoft
   [S1 file](../protocol/decisions/atom-to-bulk-operator-reduction.md#what-the-same-pseudopotential-buys-us)
   at both centers. Use the [recorded migration](../protocol/path-migrations/native-storage-001/)
   only with separate access authority. Authenticate the resolved source,
   staged copy and actual input before and after use. No regenerated UPF or
   substitution of the prospective PseudoDojo branch. This auxiliary problem
   does not redefine the [periodic Si parent](../../../../specification/ksdft2Effmass.physical-specification.v1.md).
3. **State.** Start with a constrained unpolarized comparison (`nspin=1`),
   not a claim about the molecular ground state. A proposed integer occupation
   list begins with $(2,2,2,2)$ and has zeros thereafter. If the frontier cuts
   a degenerate group, stop that interpretation; an equally occupied ensemble
   needs a separately specified branch. As sensitivity controls consider
   collinear `nspin=2` sectors $(N_\uparrow,N_\downarrow)=(4,4),(5,3)$ on one
   signed axis, filling the indicated counts with ones per channel, then zeros.
   Neither fixes a total-spin eigenstate. Check applied and final occupations,
   integrated and site-resolved spin and charge with their partition, and
   spatial symmetry. Retain both spin blocks. Neither zero net moment nor an
   average of the blocks establishes the unpolarized operator.
4. **Continuation.** Freeze the occupation vectors, seeds and branch-matching
   rule before looking at hopping. Compare independent starts with continuation
   in both distance orders. Follow complete separated groups, recording gaps,
   density, spin, inversion and axial character, and principal angles between
   successive subspaces. Compare different geometries only with a declared
   transport into a common metric space and a bound on its loss; the USPP
   metric changes as the ions move. For unequal occupations track the density
   operator too. Band index, energy order and SCF success are not state labels.
   Keep competing solutions separate; break the curve at an unresolved crossing,
   hysteresis or loss of identity. Do not select the branch closest to bulk.
5. **Isolation.** Use one explicitly listed crystal Γ point and full-complex
   storage as the proposed primary representation. Treat `assume_isolated='none'`
   as a periodic array. At each distance increase $L$ through at least three
   sizes with fixed center convention and axes. Track density and trial tails at the walls,
   nearest-image separation, state identity and changes of the **whole block**.
   A separately qualified Martyna–Tuckerman series would test electrostatic
   sensitivity, not remove wavefunction overlap with images. Vary wavefunction
   and density cutoffs, FFT grids, SCF and eigenvector tolerances separately;
   repeat the finest controls together in the largest cells. Record actual
   grids and translation/rotation sensitivity. Stable total energy or two
   similar blocks are not a bound on the infinite-box error. Without a justified
   remaining-image allowance, report finite-cell results only.

### QE source checks, not provider capabilities

The following references are relative to [QE 7.5 `PW/`](https://github.com/QEF/q-e/tree/770a0b2d12928a67048e2f3da8d10d057e52179e/PW).
They identify what a future Project Koios Simulations integration must verify.

- `Doc/INPUT_PW.def:1029–1051,4213–4235`, `src/setup.f90:325–348` and
  `src/weights.f90:44–63`: `occupations='from_input'` needs one spatial point,
  explicit `nbnd` and a complete list per spin. Check the weights including
  spin normalization, not only the input sum. `one_atom_occupations` is not
  dimer state tracking. No unreviewed switch to smearing.
- `Doc/INPUT_PW.def:1591–1622,3880–3891` and `src/input.f90:1235–1237,1369–1406`:
  distinguish the explicit point from `K_POINTS gamma` optimization and a
  periodic cell from a correction to both energy and potential. Verify the
  actual storage flags and boundary treatment, not just the requested ones.
- `src/h_psi.f90:136–151,199–235` and `src/s_psi.f90:10–16,78–89,117–122`:
  require qualified actions on the **trial columns**, including the kinetic,
  screened local and nonlocal terms and the overlap with fresh projector
  contractions for the same inputs. Require independent reference probes,
  including columns outside the occupied span. The routines are not evidence
  that ordinary output exposes those actions. A saved-band decoder or an
  [overlap preflight](../reduction/common-space/native-symmetry-preflight.md)
  does not qualify a molecular SCF Hamiltonian, spin profile or restart.

## From trial columns to one directed block

Require separately qualified $3s$ and $3p$ solutions of the [C1 occupied
reference](atomic-reference.md), not an optional empty channel. Freeze their identities, radial signs,
interpolation and tail treatment before examining the pair. Multiply $u_l(r)/r$
by the real angular factors $1/\sqrt{4\pi}$ and $\sqrt{3/(4\pi)}\,(x,y,z)/r$
about **each** site in the same right-handed axes. Do not orient both
longitudinal lobes toward the bond.
Translate the functions to the recorded centers and represent them in the
native plane waves. For basis $e^{iG\cdot r}/\sqrt\Omega$ the coefficient
translation factor is $e^{-iG\cdot R_a}$. Verify normalization, origin shifts,
Miller order, angular phases and cutoff loss against an independent transform.
Do not substitute a beta projector, an atomic population or a Wannier label.

For one geometry and spin channel, let $Hc=ESc$ with $H$ in eV and $S$ the
positive dimensionless overlap. Bind both to the same converged density, site
order, basis and energy zero. Form the eight-column matrix $F$ in order
$(s,p_x,p_y,p_z)_A,(s,p_x,p_y,p_z)_B$. The primary target uses the full
finite plane-wave space, **not** the occupied space. Require $HF$ and $SF$;
record native units and conversions. Retain the following matrices at working
precision, including both directions of the bond:

$$
G_F=F^\dagger SF,\quad K=F^\dagger HF,\quad W=G_F^{-1/2},\quad
Q=FW,\quad h=W K W,\quad B=h_{A p,B p}.
$$

Use the positive Hermitian inverse square root on **all eight** columns before
extracting the $p$ subblock. Orthogonalizing only the six $p$ columns is a
different experiment. Check Hermiticity of $G_F,K$ and positive definiteness
of $G_F$ with uncertainty before forming $W$. Then check $Q^\dagger SQ=I$,
$h=Q^\dagger H Q$ and $h_{B p,A p}=B^\dagger$ without generating the reverse
from the forward block. A shift $H\mapsto H+cS$ must give
$K\mapsto K+cG_F$, $h\mapsto h+cI$ and unchanged $B$. No pseudoinverse,
post hoc phase fit, symmetrization or dropped direction. This is compression,
not elimination of the rest of the spectrum.

Report the Gram spectrum, conditioning and site mixing. For instance, with
$F_A$ the four A trials and $Q_A$ the corresponding orthogonalized columns,
report $\|(I-\Pi_A)Q_A\|_{S,F}$ and its B counterpart, where
$\Pi_A=F_A(F_A^\dagger S F_A)^{-1}F_A^\dagger S$ and
$\|X\|_{S,F}^2=\operatorname{tr}(X^\dagger SX)$. This is departure from the
original site span, not charge transferred to the other atom.

### Why a band list does not replace the actions

For a retained $S$-orthonormal eigenframe $\Psi$ with diagonal energies $E$,
let $C_b=\Psi^\dagger SF$. The projected trials $\Psi C_b$ have Gram
$C_b^\dagger C_b$ and energy matrix $C_b^\dagger E C_b$. Check their rank and
report the omitted Gram $G_F-C_b^\dagger C_b$ and energy contribution
$K-C_b^\dagger E C_b$ in a common zero, allowing for eigensolver residuals.
Transform the energy matrix too if the band basis rotates. Four doubly occupied
states alone give rank at most four. Even full rank and small lost norm do not
bound the hopping error without energy control. Without a qualified comparison
or omitted-space bound, label this a **band-projected** result only.

### Numerical decision and two-center test

For example, let hats denote estimates and $\epsilon_G,\epsilon_K$ bound their
spectral-norm errors for Hermitian matrices in one fixed energy reference. If
$m=\lambda_{\min}(\widehat G_F)-\epsilon_G>0$, the positive square-root
Sylvester equation followed by inversion gives
$\|W-\widehat W\|_2\le\epsilon_G/(2m^{3/2})$. Thus in exact arithmetic

$$
\|B-\widehat B\|_F\le\sqrt3\left(
\epsilon_K/m+\|\widehat K\|_2\epsilon_G/m^2\right).
$$

The two inverse factors each have norm at most $1/\sqrt m$; restricting to a
three-row block costs at most $\sqrt3$ from spectral to Frobenius norm. Add
roundoff and action/serialization uncertainties not already counted. Keep
state ambiguity, frame transport, numerical convergence, image effects and
model error separate. If positivity or conditioning is unresolved, stop. Do
not infer a sign from an interval containing zero.

For $P=nn^{\mathsf T}$ and $T=I-P$, project onto the **real** two-center family:

$$
u_d=\operatorname{Re}\operatorname{tr}(PB),\qquad
v_d=\tfrac12\operatorname{Re}\operatorname{tr}(TB),\qquad
D_d=B-u_dP-v_dT.
$$

This minimizes the squared Frobenius error with real coefficients. Retain all
imaginary, antisymmetric and transverse-splitting contributions in $D_d$. For
fixed axes and direction, a block error of at most $\eta$ in Frobenius norm
bounds the two strength errors by $\eta$ and $\eta/\sqrt2$ respectively. Budget
direction error separately. Under an active proper rotation $R$ of the physical
pair in fixed laboratory axes require $B'\simeq RBR^{\mathsf T}$ for the same
rotated state; exchanging the labels requires $B'\simeq B^\dagger$. Compare
entries, not just norms. The axial-to-diagonal rotation is not a symmetry of
the cubic image lattice. Count the finite-box difference as a sensitivity
check, not evidence of broken molecular symmetry. For a predeclared remainder
limit $r_*$ in eV, reject the two-strength description if
$\|\widehat D_d\|_F-\eta>r_*$, accept at that accuracy only if
$\|\widehat D_d\|_F+\eta\le r_*$, and otherwise report inconclusive. This uses
contractivity of the orthogonal remainder in the real Frobenius inner product
at fixed direction; include any additional direction uncertainty first.

## Synthetic checks before a material attempt

- **Zero and phase.** Take $s=1/4$, $e=2$, $t=-1$ in the two-trial example
  (energies in eV). Expect $E_+=4/5$, $E_-=4$, $\tau=-8/5$. Adding $4S$ to
  $H$ in eV makes the raw off-diagonal zero, not $\tau$. Flipping B's sign
  reverses $\tau$ without changing either sorted energy. At $s=1$ stop.
- **Lost direction versus lost energy.** In an orthonormal three-state system
  with energies $(4,0,500)$ eV take $g=(\sqrt{99}\,e_2+e_3)/10$ and trial
  columns $(g+e_1)/\sqrt2,(g-e_1)/\sqrt2$. The full off-diagonal is $+1/2$ eV.
  Keeping only states 1 and 2 gives Gram eigenvalues $1,0.99$ but after symmetric
  orthogonalization the off-diagonal is $-2$ eV. A rank test misses the sign error.
- **Direction and residual.** Reuse the [A2 rotated and reversed controls](../../../../python/tests/ksdft2effmass/model_systems/slater_koster/model/test__DiamondSp3sStarModel__two_center_hopping__pp_transfer_residual.py).
  Also add $i\lambda P$ to a real ideal block: strengths must not move, while
  the remainder norm becomes $|\lambda|$ and the reverse conjugates the term.
- **Association.** Reject stale projector contractions, mismatched density or
  spin, mixed cell origins, duplicated metric factors and an unresolved state
  change despite successful process exits. A consistent reordering of all
  native coordinates must leave the reported block unchanged.

## What could pass to C3

Freeze each eligible $B,u_d,v_d,D_d$ with distance, branch, axes, channel order,
uncertainty and all failed controls **before** evaluating a recipient. Keep an
unresolved entry or sector explicit. A no-refit prediction uses $u_dP+v_dT$ at
the same distance; it does not add $D_d$ or tune signs on the bulk residual.
Require independent identification of both recipient site frames and spin,
including any change of orthogonalization environment. Otherwise transfer is
undefined. This does not complete the ten-orbital basis, repair S110, resolve
CSD2 or authorize CSD3. The [hopping-first protocol](../research-protocol/README.md)
and all sampling roles remain unchanged.

Before any run, separately approve the state and geometry schedule, convergence
and isolation budgets, provider action checks, exact inputs, build, commands,
resource limits and retention rights. Record each attempt, including failures,
with immutable source and output identities. Neither a calculator invocation
nor a new evidence record is authorized by this design.
