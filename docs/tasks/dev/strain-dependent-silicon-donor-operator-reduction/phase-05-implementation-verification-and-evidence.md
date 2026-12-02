# Phase 5: implementation, verification, and evidence

## Status

`PLANNING ONLY — NO EXTERNAL EXECUTION AUTHORITY`

## Ownership

PhysKit owns reusable quantity, lattice, finite-matrix, and generic linear-algebra
mechanics. Project Koios simulations owns Quantum ESPRESSO/Wannier90 execution, parsing,
and provider artifacts. KSD owns P:Si physical identity, matched bulk/dopant correlation,
impurity extraction, multivalley admission, reduction/error policy, qubit-study
composition, evidence, and interpretation.

Concrete strain tensors, donor placements, central-cell parameters, isotope/device
settings, meshes, and reports belong to a calculation package rather than reusable
source.

## Implementation sequence

1. Add synthetic six-valley fixtures with exact cubic and tetragonal controls.
2. Add immutable ordered valley-basis and strain records with explicit units.
3. Add independent deformation-potential and central-cell reconstruction.
4. Add the selected projection or resolvent reduction using checked solves.
5. Add spatial single-donor envelopes before hyperfine extraction.
6. Add an explicit electron/nuclear spin product space and hyperfine estimator.
7. Add a separate interacting two-donor parent before exchange or Heisenberg reduction.
8. Add provider-backed P:Si only after the existing physical specialization,
   alignment, basis-admission, and provenance gates are satisfied.

## Independent verification

The verifier must independently reconstruct:

- strain-induced valley shifts and common hydrostatic subtraction;
- central-cell channel structure and symmetry;
- retained/complementary projectors and reduction residuals;
- spatial normalization and donor-site density estimator;
- hyperfine frame/tensor properties;
- donor-pair singlet/triplet energy difference; and
- the final spin-operator spectrum in a separately assembled basis.

## Protected operations

No new strained Si or P:Si Quantum ESPRESSO/Wannier90 execution, isotope/device
calculation, dependency, retained evidence, or publication claim is authorized. A future
execution request must report the exact structure, strain and donor inventory,
pseudopotentials, spin/charge branch, cutoffs, meshes, outputs, runtime, storage, and
resources.

## Exit condition

Synthetic one- and two-donor controls are software-verified, the physical branch is
closed, provider admission is reviewed, resource bounds are known, and any external
execution has separate human authorization. Passing tests does not establish qubit
performance or experimental validity.

## References

- [Physical Reference Specification v1](../../../../specification/ksdft2Effmass.physical-specification.v1.md).
- [P:Si continuum-reduction research definition](../../../research/ksdft2Effmass.09.md).
- [Quantum ESPRESSO/Wannier90 provider boundary](../strain-dependent-superconducting-operator-reduction/phase-01a-qe-wannier90-provider-pipeline.md).
- [Repository semiconductor-source register](../../../research/literature-reviews/impurity-defect-1d/source-register.md).
- [Task-level literature anchors](index.md#literature-anchors).
