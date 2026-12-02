# Phase 2: subspace partition and projectors

## Status

`PROPOSED — REQUIRES AN ADMITTED PHASE-1 PARENT`

## Objective

Identify the low-energy target space \(P\) and complementary space \(Q\) before selecting
a reduction method. Equality of dimensions, nearby eigenvalues, or matching labels does
not establish state-space identity.

## Required mathematical contract

For each admitted strain point, define orthogonal projectors. The displayed
matrix formulas assume an orthonormal parent basis and its physical inner
product. A nonorthogonal or ultrasoft-pseudopotential representation must first
supply its metric and an admitted orthonormal representation; Euclidean
conjugate transpose must not silently replace the metric adjoint.

In that orthonormal representation,

\[
P(\epsilon)^2=P(\epsilon)=P(\epsilon)^\dagger,
\qquad
Q(\epsilon)=I-P(\epsilon).
\]

The parent operator is then partitioned as

\[
H(\epsilon)=
\begin{pmatrix}
H_{PP}(\epsilon) & H_{PQ}(\epsilon)\\
H_{QP}(\epsilon) & H_{QQ}(\epsilon)
\end{pmatrix}.
\]

The protocol must state whether \(P\) varies with strain and, if it does, how retained
spaces at different strain are correlated before subtraction or response analysis.

## Target-space decisions

- [ ] Define the Fermi energy or chemical-potential reference.
- [ ] Define the energy window, band inventory, orbital criteria, or spectral projector
      selecting \(P\).
- [ ] Decide whether the retained rank is fixed across strain.
- [ ] Define the discarded \(Q\) sector and prove \(P+Q=I\) on the declared parent
      space.
- [ ] Record spectral isolation, projectability, overlap-rank, and conditioning gates.
- [ ] Distinguish spectral selection, disentanglement, projection, coordinate
      compression, and truncation.
- [ ] Define the map between normal-state retained coordinates and any later Nambu
      doubling.

## Existing capability and gap

The repository already specifies retained/complementary spaces, projection, compression,
and represented-operator basis alignment for one-particle models. Selected synthetic
strain workflows construct retained frames from low eigenvectors and a projected seed.
They do not define a superconducting pairing window or an interacting \(P/Q\)
partition near a Fermi surface.

## Diagnostics

At minimum retain:

- projector idempotency and Hermiticity defects;
- retained/complementary completeness defect;
- \(H_{PQ}\) and \(H_{QP}\) coupling norms;
- invariance defect \(\lVert[H,P]\rVert\);
- retained/exterior spectral separation and conditioning;
- cross-strain principal angles or another declared state-identification diagnostic; and
- typed inapplicability when the selected rank or correlation fails.

## Exit condition

The complete parent, \(P\) space, \(Q\) space, block operators, and cross-strain
identification are explicit and independently reconstructable. No downfolding formula is
selected merely by completing this phase.
