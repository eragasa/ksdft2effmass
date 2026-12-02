# Phase 1: strained normal-state parent

## Status

`PROPOSED — REQUIRES PHASE 0`

## Objective

Construct a normal-state Hamiltonian whose structural, basis, and coefficient dependence
on strain is explicit before introducing projection or superconducting pairing.

## Structural map

For a homogeneous deformation, a candidate convention is

\[
F(\epsilon)=I+\epsilon,
\qquad
R_i(\epsilon)=F(\epsilon)R_i^{(0)}.
\]

The protocol must state whether \(\epsilon\) is symmetric infinitesimal strain, a finite
deformation parameter, or shorthand for a more general deformation gradient. It must
also state whether internal coordinates remain affine or are separately relaxed.

Every strained geometry must retain units, orientation, determinant/measure, basis
offsets, periodic identification, and a map to the reference state space. Geometry alone
does not identify orbitals at different strain.

## Coefficient response

A candidate synthetic hopping law is

\[
t_{\alpha\beta}(R_{ij},\epsilon)
=
t_{\alpha\beta}^{(0)}
\exp\!\left[
-\beta_{\alpha\beta}
\left(
\frac{\lVert R_i(\epsilon)-R_j(\epsilon)\rVert}{d_{0,\alpha\beta}}-1
\right)
\right].
\]

Before use, the protocol must define:

- the ordered orbital pair \((\alpha,\beta)\), oriented displacement, and Hermitian
  conjugate relation;
- the reference distance and units;
- whether \(\beta_{\alpha\beta}\) is synthetic, fitted, literature-sourced, or derived
  from electron--phonon matrix elements;
- onsite, crystal-field, spin--orbit, and interaction responses rather than silently
  holding them fixed; and
- the strain range over which the law is admitted.

The existing rank-two M2 control supplies only a synthetic scalar radial-response donor.
It is not a general Harrison or material electron--phonon model.

## Operator representation

The normal-state second-quantized expression may be written

\[
H_0(\epsilon)
=
\sum_{ij\alpha\beta\sigma}
t_{\alpha\beta}^{ij}(\epsilon)
 c_{i\alpha\sigma}^{\dagger}c_{j\beta\sigma}.
\]

The software boundary should normally store and evaluate the corresponding finite matrix
coefficients in an explicit ordered one-particle basis. Creation and annihilation
operators retain canonical anticommutation relations; strain changes coefficients and
possibly basis correlation, not their normalization.

## Required tasks

- [ ] Define the reference and strained geometry records.
- [ ] Define exact basis correlation across strain.
- [ ] Select hopping, onsite, spin--orbit, and interaction response inventories.
- [ ] Construct independent coefficient and Hermiticity references.
- [ ] Separate geometry-only, frozen-parent, and true coefficient-response controls.
- [ ] Define out-of-domain and basis-correlation failure outcomes.

## Optional first-principles route

A provider-backed parent must follow the separate
[Quantum ESPRESSO/Wannier90 provider pipeline](phase-01a-qe-wannier90-provider-pipeline.md).
Wannier Hamiltonian blocks are inputs to this phase only after their ordered basis,
geometry, units, energy reference, displacement inventory, and artifact lineage have
been admitted. Parsing a file does not establish those scientific identities.

## Exit condition

An independently checked strained normal-state parent can be evaluated in one declared
basis and energy convention. Passing software checks establishes behavior only, not
material validity or superconductivity.
