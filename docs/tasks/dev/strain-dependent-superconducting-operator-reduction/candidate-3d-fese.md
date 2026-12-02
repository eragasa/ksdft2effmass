# Candidate 3D validation track: strained FeSe

## Status

`PROPOSED ADVANCED TARGET — NOT THE FIRST BENCHMARK`

Bulk FeSe is a scientifically rich three-dimensional and nematic multiorbital system, but
it is not a computationally clean first validation target. Its structure, correlations,
spin--orbit coupling, orbital selectivity, nematicity, magnetic competition, and one-Fe
versus two-Fe descriptions create additional model error channels.

## Strain and pressure must remain distinct

Ghini *et al.* measured uniaxial-strain responses in single-crystal FeSe and reported
opposing trends of superconducting and nematic behavior under tensile and compressive
strain. Their abstract also suggests that strain alone cannot account for the high transition
temperatures of FeSe systems
([Phys. Rev. B 103, 205139 (2021)](https://doi.org/10.1103/PhysRevB.103.205139)).

This bounded attribution was checked against the authors' abstract for
[arXiv:2102.11984v1](https://arxiv.org/abs/2102.11984v1), not a full-text methods
review. Transition temperatures reported for pressure-enhanced or other
FeSe-derived systems must not be attributed generically to uniaxial or epitaxial
strain. Each number needs its own source and physical conditions. Hydrostatic
pressure, uniaxial stress, imposed strain, epitaxial constraint, and chemical
substitution are separate protocols.

## Synthetic 3D three-orbital control

A lightweight software control may use the ordered basis

\[
(d_{xz},d_{yz},d_{xy})
\]

and a three-dimensional Hermitian field

\[
H_0(k,\epsilon)=
\begin{pmatrix}
\xi_{xz} & \delta & \gamma_x\\
\delta^{*} & \xi_{yz} & \gamma_y\\
\gamma_x^{*} & \gamma_y^{*} & \xi_{xy}
\end{pmatrix}.
\]

Candidate diagonal controls may contain

\[
\xi_{xz}=e_{xz}-\eta\epsilon_{xx}
-2t_{1x}(\epsilon)\cos k_x-2t_{2y}(\epsilon)\cos k_y
-2t_{xz,z}(\epsilon)\cos k_z,
\]

with corresponding \(yz\) and \(xy\) terms. A mixed harmonic such as
\(\cos k_x\cos k_y\cos k_z\) can be used only when its real-space hopping inventory and
crystal symmetry are explicit.

No numerical constants are supplied or selected by this task. Any proposed
Poisson ratio, onsite splitting, or strain-response coefficients would remain
synthetic controls until a separate material parameterization is reviewed. The reciprocal
coordinates must state whether \(k_i\) are dimensionless crystal coordinates or carry
inverse-length units.

## Symmetry warning for the proposed matrix

In a single-site basis of even-parity d orbitals with inversion represented trivially,
real hybridizations proportional to \(\sin k_x\) or \(\sin k_y\) are odd under
\(k\mapsto-k\) and generally conflict with inversion/time-reversal constraints. Such
terms may become meaningful with sublattice offsets, a nontrivial orbital gauge, an
unfolded one-Fe representation, or spin--orbit structure, but those data must be explicit.
Any proposed `gamma_x` and `gamma_y` formulas therefore require a symmetry
derivation and must not be installed as a FeSe model by inspection; no executable
model is retained by this note.

Likewise, setting

\[
\epsilon_{zz}=-\nu\epsilon_{xx}
\]

with a scalar Poisson ratio is a named elastic control. It is not a material response
until the mechanical boundary condition and elastic tensor are selected.

## Material-model limitations

A three-orbital control omits at least the remaining Fe 3d orbitals and may omit important
spin, sublattice, glide, and chalcogen-mediated structure. A material route must decide
whether the parent uses five Fe-d-like orbitals, a larger Fe--Se basis, spinor doubling,
and a one-Fe or two-Fe cell. Selenium-p weight cannot be designated Q-space solely from
orbital names or a presumed energy separation.

## Recommended validation order

1. Qualify the 2D synthetic three-orbital control.
2. Add a synthetic 3D harmonic and verify reciprocal-axis ordering, sewing, and withheld
   three-dimensional meshes.
3. Qualify the 3D reduction without interaction or superconducting claims.
4. Select a reviewed FeSe normal-state specification and provider basis.
5. Only then select nematic, interaction, pairing, and gap-equation models.

Using Sr2RuO4 and FeSe does not by itself demonstrate dimensional universality. The
methodology must show that the same generic contracts preserve dimension-specific
geometry, basis, reciprocal sewing, and error channels without sharing material formulas
or parameters.

## Candidate acceptance metrics

- exact three-dimensional Hermiticity and crystal-symmetry covariance;
- reciprocal-boundary sewing along all axes;
- \(k_z\)-resolved band and eigenprojector errors;
- Fermi-surface topology on declared construction and withheld meshes;
- strain-dependent nematic splitting under an explicit convention;
- retained/exterior separation and reduction residuals; and
- separate errors for dimensional discretization, parent modeling, reduction, and any
  later interaction approximation.
