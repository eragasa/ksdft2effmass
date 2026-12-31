# Can a silicon dimer predict a bulk hopping block?

**Exploratory design, not an execution protocol.** The first question is whether
an interaction extracted from an isolated Si pair predicts the corresponding
matrix elements in a crystal **without a bulk refit**. A second question is whether
those matrix elements, embedded in a complete model, reproduce the bands. Neither
answer determines the other. No atom, dimer or cluster result is reported here.

## Three ways to constrain one model

- **Atom to crystal:** propose local orbital coordinates and predict bond blocks
  from smaller systems. Change the coordination at fixed bond length to test transfer.
- **Hopping first:** characterize the complete Wannier operator in its recorded
  gauge. What survives restriction of spatial support or of the allowed blocks?
- **Spectrum first:** ask which parameters reproduce the ordered spectrum and
  identity-qualified band edges of one fixed source. An isospectral change of
  basis can change individual hoppings. A spectral fit alone cannot identify them.

These are complementary questions, not three permissions to run calculations.
The [current protocol](../../research-protocol/README.md) controls execution order.
The [joint decision](../../development-plan.md#stage-6--perform-joint-admissibility-analysis)
requires the same candidate, not the best result from each route.

## What the same pseudopotential buys us

For a historical-source comparison, the [S1 inventory](../../simulations/evidence/sssp-1.3.0-pbe-efficiency-qe-7.5-accepted-s1-parent-scf-gamma-k10-c42/external-artifact-inventory.json)
identifies `run/Si.pbe-n-rrkjus_psl.1.0.0.UPF` (1,299,382 bytes, SHA-256
`ae3aefd0811f9499dbc4a72f1f9ae02ef4fc7f3568bf6f559b68668719c69e2b`).
Use the [native location map](../path-migrations/native-storage-001/migration.json)
and verify the bytes before reading the header and radial records. This scalar
PBE ultrasoft file (UPF 2.0.1) has two `PP_PSWFC` entries, `3S` and `3P`.
With the three angular components of `3P`, that gives four candidate spatial
functions per site. The `PP_BETA` nonlocal projectors are not extra valence
orbitals. In particular, they do not supply the missing fifth orbital.

The [Wannier90 trial convention](../input-records/source-associations.md) uses a
second radial `s` trial, not an identified atomic `4s` state. Even the four
similarly named channels require an overlap and symmetry check. Start with a
conditional `p–p` block test; do not pad an eight-dimensional two-site basis to
ten, or infer the cause of the S110 rank failure from this count.

For a new baseline, use the [accepted library decision](../../../../../specification/dft-pseudopotential-library/v1/index.md):
qualify the selected PseudoDojo v0.5 stringent scalar PBE Si UPF2 separately and
repeat the channel inventory. Do not mix it with the S1 source. Reusing one file
controls the ionic pseudopotential, not the self-consistent potential, occupation,
spin state, basis, energy zero or convergence.

## Construct comparable blocks, not differences between cells

1. **Atom.** Record radial functions, angular conventions, charge, spin and
   configuration. Distinguish a generating reference configuration from a new
   atomic solution. Do not read an atomic eigenvalue as a crystal onsite energy.
2. **Dimer.** At each declared separation (Å), hold the two site frames fixed in
   a common Cartesian convention. Track the electronic state, including possible
   open shells and state changes. A bonding–antibonding splitting is not a signed
   off-diagonal matrix element. Even for two equivalent orthonormal orbitals with
   equal diagonal entries the splitting is $2|t|$, independent of the phase of $t$.
3. **Cluster.** Keep the central pair fixed and add neighbors. Compare the same
   block while varying termination and cluster size separately. An apparent change
   can reflect boundary states or orthogonalization, not just coordination.
4. **Crystal.** Assemble the predicted blocks by bond orientation and translation,
   with the reverse bond given by the adjoint. Compare them with identified blocks
   of a single bulk source. Never subtract the full dimer and periodic matrices.

For each system separately, let $Hc=ESc$ be its Hermitian generalized eigenproblem
in native coordinates, with positive metric $S$. Let $F$ have the chosen trial
columns in those coordinates, after any declared projection. For a resolved,
well-conditioned positive Gram matrix, one possible fixed convention is

$$
G=F^\dagger S F,\qquad Q=F G^{-1/2},\qquad
Q^\dagger S Q=I,\qquad h=Q^\dagger H Q.
$$

This is a compression in an orthonormal frame, not elimination of the discarded
space. Record projection loss and the extent to which orthogonalization mixes
sites. A change $H\mapsto H+cS$ shifts $h$ by $cI$, so an intersite block of $h$
is independent of that constant. Raw nonorthogonal matrix elements need not be.
Onsite comparisons still require an energy reference. Use eV throughout after
explicit conversion. In the [S30 band coordinates](s30-state-identification.md)
the modeled frame is already orthonormal: do not apply the ultrasoft metric twice.

Require a documented correspondence of sites, orbital subspaces, phases, axes,
spin, symmetry actions and translations. Fix it independently of the target
residual. A spin-polarized molecular state is not automatically a spinless bulk
block. If the correspondence or rank is unresolved, report the comparison as
undefined. A partial block needs its own justified map; it cannot repair the two
rank-nine points of the original ten-orbital bridge.

## A discriminating test for the first shell

Consider a real, spinless, two-center hypothesis in identified Cartesian $p$
frames. For a unit bond direction $n$, write $P=nn^{\mathsf T}$ and $T=I_3-P$.
At a fixed distance the predicted intersite block is

$$
B_{\rm pair}(n)=v_\sigma P+v_\pi T.
$$

For a real projected block $B$ in the same convention, extract

$$
a=\operatorname{tr}(P B),\qquad b=\tfrac12\operatorname{tr}(T B),\qquad
D=B-aP-bT.
$$

Use the dimer's $a,b$ as $v_\sigma,v_\pi$ and report its own remainder. For a
cluster or bulk bond the squared Frobenius error (eV²) separates exactly:

$$
\|B-B_{\rm pair}\|_F^2=
\underbrace{(a-v_\sigma)^2+2(b-v_\pi)^2}_{\text{change in channel strengths}}
+\underbrace{\|D\|_F^2}_{\text{outside the two-center form}}.
$$

The two projectors are Frobenius-orthogonal with squared norms one and two.
Thus changing the two strengths cannot remove $D$. Keep every bond's remainder,
including any antisymmetric part, before symmetry averaging. Do not discard an
imaginary component to make a real model applicable. Compare both contributions
with numerical, state-selection and frame uncertainty before assigning a cause.

**Why individual bonds matter.** For the ideal diamond nearest neighbors, take
$n=(\pm1,\pm1,\pm1)/\sqrt{3}$ with positive sign product. The four projectors
sum to $4I_3/3$. With identical strengths on all four bonds, their contribution
to the off-diagonal sublattice block at $\Gamma$ is

$$
\sum_n B_{\rm pair}(n)=\tfrac43(v_\sigma+2v_\pi)I_3.
$$

Changing the strengths by $(2\delta,-\delta)$ leaves that sum unchanged but
changes each bond by $\sqrt{6}|\delta|$ in Frobenius norm. This algebraic control
is not a silicon measurement. Even an exact match of this entire zone-center
block can hide a wrong split between longitudinal and transverse hopping.

A second check recovers the missing contrast in this idealized model. Write
$s=\sqrt{3}n$, let $a_0$ be the conventional lattice constant, and choose
$d_s=a_0s/4$ and the intracell displacement $d_0=a_0(1,1,1)/4$. In the positive
**translation** phase convention, $k_X=(2\pi/a_0,0,0)$ gives
$\exp[i k_X\cdot(d_s-d_0)]=s_x$. Since $s_xs_ys_z=1$,

$$
\left[\sum_s s_x B_{\rm pair}(s/\sqrt{3})\right]_{yz}
=\tfrac43(v_\sigma-v_\pi).
$$

The $\Gamma$ diagonal and this $X$ entry together determine the two strengths.
Using the full bond displacement instead multiplies the $X$ entry by $i$.
This is a check on signs, phases and the **isolated shell contribution**, not a
recipe for extracting hoppings from two band energies or an unfiltered bulk matrix.

## From a bond prediction to an operator claim

Freeze one source $H_W$, model class, support, canonical parameter domain
$\Theta$, energy reference, sampling roles, losses, tolerances and validation
rules. For a cell-local symmetry-compatible unitary $C$ from model to Wannier
coordinates, compare $H_W(R)$ with $C H_{\rm TB}(R;\theta)C^\dagger$ on a common
translation inventory, including omitted blocks as zeros on the model side.
A momentum-dependent alignment generally mixes translations and needs a new
locality analysis. Without an admissible alignment the operator test is blocked,
not a measured incompatibility.

Let $A_H$ contain parameters passing the aligned operator requirements for at
least one allowed $C$, and $A_E^W$ those passing the source-relative spectral
and observable requirements. Seek one recorded $\theta\in A_H\cap A_E^W$ with
its alignment. A bounded search finding none is not a separation proof. For a
**transfer** claim, additionally keep the predicted channels fixed within
predeclared uncertainty. Label a bulk refit separately: it can support model
adequacy without supporting transfer. A successful partial block is not a full
Hamiltonian or an effective-mass validation.

Keep C6 and C12 as distinct source hypotheses. A shared-point ordered-spectrum
comparison can test construction sensitivity, not mesh convergence or cross-gauge
operator equivalence. A source-relative spectral witness is not the direct-parent
witness in the [general reduction study](../../../../../docs/research/ksdft2Effmass.05.md).
Keep parent-to-source, spatial truncation, parameterization and end-to-end errors
separate. Check valley identity before comparing curvatures or masses.

## Feasibility and stopping rules

- Prefer [QE `ld1.x`](https://www.quantum-espresso.org/Doc/INPUT_LD1.html) in
  pseudopotential **test** mode (`iswitch=2`, `file_pseudo`), not generation.
  For finite systems consider [QE `pw.x`](https://www.quantum-espresso.org/Doc/INPUT_PW.html)
  with separately qualified isolation, cell size and cutoff controls. Freeze charge,
  spin, occupations, state tracking, projection output and error checks first.
  These are auxiliary systems, not replacements for the periodic Si parent.
- [JDFTx](https://jdftx.org/CommandIonSpecies.html) documents UPF v2 input and
  [isolated Coulomb truncation](https://jdftx.org/CommandCoulombInteraction.html).
  Check the exact file, augmentation, core correction, overlap and accessible
  matrix elements before proposing a second solver. An [ORCA ECP](https://www.faccts.de/docs/orca/6.1/manual/contents/essentialelements/basisset.html)
  comparison would need a separate physical-model assessment, not a presumed
  lossless UPF conversion.
- Preserve S105 full support, the CSD2 diagnosis and human CSD3 decision, HF0–HF4
  and separate successor authorization. Keep C6's 108/108 split reserved, the
  408-point parent values evaluation-only and the 402-point confirmation geometry
  and values out of design. Previously inspected splits cannot be fresh confirmation.
  No new source, support, fit, threshold, code dependency, evidence admission or
  calculator occurrence is approved by this design.
