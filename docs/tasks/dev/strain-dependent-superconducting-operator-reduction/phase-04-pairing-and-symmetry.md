# Phase 4: effective pairing operators and symmetry

## Status

`PROPOSED — NO PAIRING MODEL OR STRAINED SYMMETRY SELECTED`

## Objective

Introduce superconducting degrees of freedom only after the normal-state parent and
reduction are defined. A one-particle reduced Hamiltonian does not itself determine a
pairing kernel.

## Effective interaction

A candidate reduced four-fermion interaction is

\[
V_{\mathrm{eff}}(\epsilon)
=
\sum_{k k' q}\sum_{\sigma\sigma'}
V_{\mathrm{eff}}(k,k',q;\epsilon)
 c_{k+q,\sigma}^{\dagger}
 c_{k'-q,\sigma'}^{\dagger}
 c_{k',\sigma'}c_{k,\sigma}.
\]

The actual contract must also identify orbital/band indices, antisymmetry, momentum and
frequency conventions, units, spin structure, and whether the vertex is bare, screened,
flow-renormalized, or phenomenological.

## Interaction reduction is a separate operation

A one-particle downfolded Hamiltonian does not determine a downfolded Hubbard or Coulomb
interaction. If an orbital interaction tensor is merely represented in a retained frame,
all of its indices must be transformed with the declared frame and independently checked
for permutation, Hermiticity, and fermionic antisymmetry conventions. Integrating out the
\(Q\) sector generally generates additional many-body terms and requires the selected
many-body reduction method.

No constrained-RPA route is selected or qualified by this task. Such a route
requires polarization
subspace definitions, frequency dependence, screening conventions, provider provenance,
and independent validation. It must not be represented as an undocumented scalar
"rescaling of U". Likewise, a Schrieffer--Wolff interaction correction is admitted only
when Phase 3 selects and verifies that method for a concrete interacting parent.

## Nambu/BdG representation

- [ ] Define the ordered Nambu basis and particle--hole conjugation convention.
- [ ] Define the normal and anomalous blocks and their units.
- [ ] State Hermiticity and particle--hole symmetry identities.
- [ ] Distinguish prescribed pairing from a self-consistent solution.
- [ ] Define how normal-state basis transformations lift to Nambu space.
- [ ] Keep electromagnetic gauge covariance distinct from the band-frame gauge used in
      current alignment studies.

## Strained point-group analysis

- [ ] Identify the unstrained point group and the subgroup preserved by each admitted
      strain family.
- [ ] Define the representation basis used to classify pairing functions.
- [ ] Branch or restrict unstrained irreducible representations to the strained group.
- [ ] Permit mixing only when the strained symmetry and selected interaction allow it.
- [ ] Record whether apparent mixing is physical, basis-induced, or a numerical
      symmetry defect.

Statements such as "strain mixes s-wave and d-wave" are not universal. The allowed
mixing depends on the original representation, residual point group, spin/orbital
structure, and interaction kernel.

## Competing channels

Charge-density-wave, magnetic, nematic, and superconducting channels may be compared only
when the selected parent and reduction produce the corresponding vertices or
susceptibilities. They must not be inferred from changes in a one-particle hopping
matrix alone.

## Verification requirements

- independent fermionic antisymmetry checks;
- exact Nambu block-shape and basis-correlation checks;
- Hermiticity and particle--hole residuals;
- symmetry-operation covariance for the normal and anomalous blocks;
- irrep projection completeness and orthogonality; and
- synthetic controls with known unmixed and symmetry-allowed mixed channels.

## Exit condition

A declared interaction model produces a typed effective pairing operator in an exact
Nambu basis, with strained symmetry classification and independent algebraic checks. No
transition temperature claim follows until Phase 5.
