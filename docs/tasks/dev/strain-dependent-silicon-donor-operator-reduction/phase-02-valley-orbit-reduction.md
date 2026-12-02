# Phase 2: valley-orbit subspace and reduction

## Status

`PROPOSED — REQUIRES AN ADMITTED PHASE-1 PARENT`

## Objective

Define the retained donor orbital space and complementary valley/orbital space without
assuming that the \(\pm z\) indices are always the low-energy sector.

## Partition

The retained projector may depend on strain. The matrix formulas below assume
an orthonormal parent representation of the physical inner product; a
nonorthogonal provider basis needs an explicit metric and admitted conversion
before these Euclidean-adjoint formulas apply:

\[
P(\epsilon)^2=P(\epsilon)=P(\epsilon)^\dagger,
\qquad
Q(\epsilon)=I-P(\epsilon).
\]

At zero strain the six valleys are symmetry-related before donor valley-orbit coupling.
Under finite strain, the lowest valley pair depends on strain sign, axis, central-cell
mixing, interfaces, and excited envelopes. A fixed index partition is valid only for a
bounded protocol that proves this ordering and tracks the retained space continuously.

## Reduction

A Feshbach--Loewdin candidate is

\[
H_{\mathrm{eff}}(E,\epsilon)
=
H_{PP}+H_{PQ}(E-H_{QQ})^{-1}H_{QP}.
\]

The target energy is a declared spectral parameter, not automatically a Fermi energy.
Using an eigenvalue of the complete parent as the input is useful for identity testing but
is circular as a predictive calculation. The producer must use a checked linear solve,
report resolvent conditioning, and fail closed near the Q spectrum.

A Schrieffer--Wolff route is a separate perturbative unitary reduction with its own gap,
small-parameter, order, and remainder contracts.

## Review of the proposed six-by-six script

The six-by-six sketch discussed here is conceptual; this task does not retain
or identify an executable implementation. Such a sketch must not be used to
claim Si:P exchange because:

- the equal-entry donor matrix does not represent central-cell channel symmetry;
- the fixed \(\pm z\) P-space fails at zero strain and may fail for the opposite strain
  convention;
- the exact-parent ground eigenvalue makes the downfolding target circular;
- explicit inversion should be replaced by a residual-checked solve;
- strain values of 2% and 5% are not admitted material controls; and
- the output remains a single-donor orbital operator.

## Diagnostics

Retain projector defects, valley populations, retained/exterior spectral separation,
\(P/Q\) coupling, resolvent condition, solve residual, reduced/full spectral residuals,
and cross-strain principal angles.

## Exit condition

A bounded retained donor orbital model reproduces selected full-parent states with an
independent verifier and explicit failure outcomes. No arbitrary scalar mapping from its
eigenvalue splitting to exchange is admitted.

## References

- [Formal projection and energy-dependent downfolding distinction](../../../research/ksdft2Effmass.02.md).
- W. Kohn and J. M. Luttinger, "Theory of donor states in silicon,"
  [Phys. Rev. 98, 915--922 (1955)](https://doi.org/10.1103/PhysRev.98.915).
- J. K. Gamble *et al.*, "Multivalley effective mass theory simulation of donors in
  silicon," [Phys. Rev. B 91, 235318 (2015)](https://doi.org/10.1103/PhysRevB.91.235318).
- [Generic numerical reduction requirements](../strain-dependent-superconducting-operator-reduction/phase-03-operator-reduction.md#numerical-implementation-requirements).
