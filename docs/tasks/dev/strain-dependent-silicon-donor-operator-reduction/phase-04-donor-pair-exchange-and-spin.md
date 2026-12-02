# Phase 4: donor-pair exchange and spin Hamiltonian

## Status

`PROPOSED — TWO-DONOR INTERACTING PARENT ABSENT`

## Objective

Derive exchange from a two-donor, two-electron problem rather than assigning it from a
single-donor matrix splitting.

## Required parent

The parent must identify donor positions on the silicon lattice, charge and electron
count, spatial envelopes/Bloch phases, electron--electron interaction, dielectric model,
interface/electric-field environment, and antisymmetrized two-electron state space.
Atomic-scale donor displacement is part of the scientific input because intervalley
interference can strongly affect tunnel and exchange couplings.

A common exchange definition is

\[
J(\epsilon)=E_T(\epsilon)-E_S(\epsilon),
\]

with the sign convention stated explicitly. Heitler--London, Hund--Mulliken,
configuration-interaction, and Schrieffer--Wolff/Hubbard reductions are distinct
approximations and require separate admissibility and error contracts.

## Effective spin operator

After orbital and charge excitations are reduced, a candidate low-energy operator is

\[
H_{\mathrm{spin}}
=
\sum_{a=1}^{2}\mathbf S_a\cdot A_a(\epsilon)\mathbf I_a
+J(\epsilon)\mathbf S_1\cdot\mathbf S_2
+H_Z+H_{\mathrm{anisotropic}}.
\]

The isotropic Heisenberg form is not guaranteed when SOC, interfaces, magnetic-field
gradients, or anisotropic exchange are retained.

The proposed quantity

```text
exp(-abs(max(eigenvalue) - min(eigenvalue)))
```

is not an exchange modifier: its exponent is dimensionful unless an energy scale is
supplied, and no two-electron singlet/triplet physics enters its construction.

## Required tasks

- [ ] Define a donor-pair geometry inventory and displacement uncertainty.
- [ ] Select the interacting orbital approximation and dielectric screening.
- [ ] Construct singlet/triplet or equivalent spin-sector energies independently.
- [ ] Quantify valley-interference and envelope-overlap contributions.
- [ ] Define the validity of isotropic Heisenberg reduction.
- [ ] Keep exchange error separate from one-donor, hyperfine, and device errors.

## Exit condition

A two-electron calculation produces an independently verified, unit-bearing exchange
parameter and a justified spin-operator form over a bounded strain and donor-geometry
domain.

## References

- B. Koiller, X. Hu, and S. Das Sarma, "Strain effects on silicon donor exchange:
  Quantum computer architecture considerations,"
  [Phys. Rev. B 66, 115201 (2002)](https://doi.org/10.1103/PhysRevB.66.115201).
- J. K. Gamble *et al.*, "Multivalley effective mass theory simulation of donors in
  silicon," [Phys. Rev. B 91, 235318 (2015)](https://doi.org/10.1103/PhysRevB.91.235318).
- B. Voisin *et al.*, "Valley population of donor states in highly strained silicon,"
  [Mater. Quantum Technol. 2, 025002 (2022)](https://doi.org/10.1088/2633-4356/ac5d1d).
- [Semiconductor effective-mass source disposition](../../../research/literature-reviews/impurity-defect-1d/claim-to-source-matrix.md#semiconductor-effective-mass-sources).
