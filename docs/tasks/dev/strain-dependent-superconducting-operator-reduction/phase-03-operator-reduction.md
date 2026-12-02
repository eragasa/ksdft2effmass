# Phase 3: operator-reduction method

## Status

`HUMAN METHOD DECISION REQUIRED — REQUIRES PHASE 2`

## Objective

Select one reduction whose mathematical object, approximation order, state space, and
error meaning match the intended superconducting study.

## Candidate A: projection and compression

\[
H^{(P)}=PHP\big|_{\operatorname{Range}(P)}.
\]

This is the closest route to currently installed KSD mechanics. It omits virtual effects
mediated through \(Q\) unless they have already been absorbed into fitted parameters. It
is appropriate only when the retained space is invariant or the omitted coupling has a
separately bounded effect.

## Candidate B: Feshbach--Loewdin downfolding

\[
H_{\mathrm{eff}}(E)
=
H_{PP}+H_{PQ}(E-H_{QQ})^{-1}H_{QP}.
\]

This route requires an explicit spectral-energy domain, resolvent existence, pole and
conditioning policy, and a nonlinear or self-consistent eigenvalue interpretation. The
repository documents this distinction. No resolvent implementation is admitted
for this proposed family by these notes; implementation availability and scope
must be reviewed before use.

### Numerical implementation requirements

A candidate routine that partitions matrix indices and evaluates the expression above is
a Feshbach--Loewdin/Schur-complement calculation at a supplied energy; it is not by
itself a Schrieffer--Wolff transformation or an effective pairing calculation.

The implementation must not:

- assume `E = 0` without an admitted energy zero and target-energy convention;
- treat arbitrary matrix indices as low-energy bands when the matrix basis contains
  Wannier orbitals rather than energy eigenstates;
- form an explicit dense inverse when a checked linear solve can evaluate the resolvent
  action;
- add an imaginary broadening after singularity as an automatic fallback;
- discard complex values with `real_if_close`; or
- call the result a pairing Hamiltonian when it contains only one-particle blocks.

Instead, a bounded producer should:

1. validate a finite Hermitian parent and exact ordered basis;
2. receive an explicit orthonormal retained frame or reviewed index partition in that
   basis;
3. construct \(H_{PP},H_{PQ},H_{QP},H_{QQ}\) with exact state-space identities;
4. receive the target energy and its unit/reference explicitly;
5. assess the distance from that energy to the spectrum of \(H_{QQ}\) and apply a
   declared conditioning gate;
6. solve
   \[
   (E I-H_{QQ})X=H_{QP}
   \]
   without materializing the inverse;
7. assemble \(H_{PP}+H_{PQ}X\); and
8. retain Hermiticity, solve residual, condition, coupling, and basis-correlation
   diagnostics.

A complex spectral parameter or broadening may be supported only as a separately named
resolvent protocol with complex-output semantics. Singular or insufficiently separated
real-energy requests otherwise fail closed.

## Candidate C: Schrieffer--Wolff reduction

A unitary transformation \(e^{-S}He^S\) is chosen perturbatively to suppress the
\(P/Q\) coupling to a declared order. This route requires:

- a small-parameter and spectral-gap assumption;
- a convention and solver for the anti-Hermitian generator \(S\);
- an exact truncation order and remainder estimate; and
- independent reconstruction of the transformed off-diagonal residual.

The shorthand scale \(t^2/U\) is model-dependent and must not be imported unless the
selected parent defines the corresponding hopping and interaction scales.

## Wannier route is not a substitute name for downfolding

Wannier90 may supply a localized representation of a selected one-particle subspace.
Disentanglement can change the projector; localization changes the basis within the
selected subspace. Neither operation alone integrates out interacting modes or produces
a four-fermion pairing vertex. A first-principles route must state what additional
interaction and reduction operation follows Wannierization.

For a reciprocal mesh, every point must retain the same ordered basis and declared
\(P/Q\) correlation or an explicit varying-projector contract. Eigenvalue calculation
alone does not track band identity through crossings. Mesh sewing, degeneracies,
principal angles, and rank failure must be handled before interpreting a pointwise loop
as one global reduced model.

## fRG is a separate many-body program

Functional renormalization group evolves interaction vertices along a cutoff scale. It
requires a regulator, flow equations, vertex truncation, momentum/frequency
parameterization, stopping criteria, instability classification, and independent
convergence assessments. It should not be implemented as another strategy inside a
one-particle downfolding class.

## Required decision

- [ ] Select exactly one first reduction path.
- [ ] State its domain, assumptions, approximation order, and failure outcomes.
- [ ] Define how strain enters energy denominators, generators, or flow initial data.
- [ ] Define independent references that do not call the producer implementation.
- [ ] Separate reduction error from parent-model, strain-response, discretization,
      fitting, and support-truncation errors.

## Recommendation

For the first synthetic software control, use projection/compression as the baseline and
add a small bounded Feshbach--Loewdin reference only after a resolvent contract is
reviewed. Defer Schrieffer--Wolff and fRG until a parent interaction model makes their
assumptions meaningful.

## Exit condition

One reduction method has a reviewed typed request/result contract, independent reference,
bounded resource model, and explicit approximation/failure semantics. This phase does
not yet define a superconducting order parameter.
