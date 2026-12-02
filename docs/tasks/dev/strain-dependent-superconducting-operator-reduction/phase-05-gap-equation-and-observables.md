# Phase 5: gap equation and observables

## Status

`PROPOSED — REQUIRES AN ADMITTED PHASE-4 PAIRING KERNEL`

## Objective

Solve a bounded superconducting instability or mean-field problem and connect the reduced
operator to explicitly defined observables.

## Method decision

A BCS-like static gap equation and an Eliashberg equation are different models. The
protocol must select one and state whether momentum, band, orbital, Matsubara-frequency,
self-energy, and retardation dependence are retained.

A candidate static multiband equation is

\[
\Delta_i(k;\epsilon)
=
-\frac{1}{N}
\sum_{k',j}
V_{ij}(k,k';\epsilon)
\frac{\Delta_j(k';\epsilon)}{2E_j(k';\epsilon)}
\tanh\!\left(\frac{E_j(k';\epsilon)}{2k_B T}\right).
\]

Before implementation define the quasiparticle energies, chemical potential, momentum
weights, kernel normalization, temperature units, cutoff, and treatment of degeneracies
and complex phases.

## Linearized transition problem

For a transition-temperature calculation, prefer an explicitly linearized kernel
\(K(T,\epsilon)\). The criterion for \(T_c\) must state whether the leading eigenvalue
crosses one, how crossings are bracketed, and how unresolved or multiple leading
channels are represented. A sampled crossing is not a continuum or convergence
certificate.

## Candidate outputs

- [ ] leading pairing eigenvalue versus strain and temperature;
- [ ] bounded \(T_c(\epsilon)\) estimate with numerical uncertainty;
- [ ] normalized order-parameter vector in the declared basis;
- [ ] strained point-group classification and channel weights;
- [ ] nodal or fully gapped classification on a declared mesh;
- [ ] optional BdG spectrum and density-of-states diagnostics; and
- [ ] separate parent, reduction, kernel-discretization, and nonlinear-solver error
      channels.

Topology, condensation energy, susceptibilities, and phase competition require
additional definitions and must not appear automatically in the first result contract.

## Numerical qualification

- freeze construction and withheld evaluation meshes before observing outcomes;
- test temperature and momentum refinement separately;
- preserve complex phase/gauge conventions;
- report eigenvalue separation and channel degeneracy;
- use independent residual reconstruction for the gap equation; and
- distinguish software consistency from physical validation and experimental agreement.

## Exit condition

The selected equation has a typed request/result, bounded solver, independent residual
verification, refinement protocol, and exact observable definitions. Any material or
experimental interpretation remains a separate validation stage.
