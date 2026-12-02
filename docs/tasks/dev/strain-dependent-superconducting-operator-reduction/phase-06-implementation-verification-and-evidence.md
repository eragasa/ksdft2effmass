# Phase 6: implementation, verification, and evidence

## Status

`PLANNING ONLY — NO EXECUTION AUTHORITY`

## Objective

Define software and calculation ownership after the scientific phases select one coherent
model. This phase must not turn an incomplete methodology into an executable campaign.

## Source ownership

Reusable behavior belongs to cohesive domain owners:

- unit-bearing geometry and lattice primitives;
- finite matrix and operator records;
- projectors, resolvents, and block decompositions;
- generic eigensystem and linear-solver mechanics;
- Nambu/BdG algebra once its conventions are selected;
- symmetry representation and projection mechanics; and
- bounded gap-kernel assembly and residual evaluation where genuinely model-neutral.

KSD retains scientific model identity, basis/state-space correlation, admissibility,
reduction and error meaning, strain-study composition, thresholds, verification policy,
evidence, and interpretation. Concrete material parameters, pairing channels, strain
inventories, meshes, and reports belong to a calculation package. Provider execution and
Wannier-format parsing follow the
[Quantum ESPRESSO/Wannier90 provider boundary](phase-01a-qe-wannier90-provider-pipeline.md);
KSD must not add a competing parser or silently depend on WannierBerri or Pymatgen.

## Software sequence

- [ ] Add immutable typed scientific records with explicit units and ordered bases.
- [ ] Implement the cheapest synthetic analytic controls first.
- [ ] Keep producer and independent verifier calculation routes separate.
- [ ] Add property and synthetic-oracle tests for every algebraic identity.
- [ ] Add bounded numerical verification with explicit tolerances and failure outcomes.
- [ ] Use checked linear solves rather than explicit resolvent inverses and reject
      singular or insufficiently conditioned requests without automatic broadening.
- [ ] Define resource preflight before dense rank/momentum/frequency scaling.
- [ ] Add serialization only at durable boundaries.
- [ ] Add calculation, verification, and rendering actions only after protocol closure.

## Independent verification inventory

At minimum independently reconstruct:

1. strained geometry and bond vectors;
2. coefficient responses and Hermitian pairs;
3. \(P/Q\) completeness and block operators;
4. the selected reduction and its residual/remainder;
5. Nambu/BdG algebra and particle--hole symmetry;
6. pairing-kernel antisymmetry and strained-group projections; and
7. the gap-equation residual and reported observables.

The verifier must not import the producer's calculation implementation or repeat the same
formula through a shared private helper.

## Calculation lifecycle

A future calculation package requires:

- a stable family identity and exact protocol revision;
- immutable request and result records;
- source, dependency, environment, and input provenance;
- no-overwrite execution identity and atomic finalization;
- producer-independent verification bound to exact result bytes;
- authenticated rendering from admitted results; and
- explicit evidence status that cannot be upgraded by tests alone.

## Protected operations

Production Quantum ESPRESSO/Wannier90 execution, cluster/cloud work, new dependencies,
retained evidence generation, publication claims, and release actions require separate
human authorization. Before an authorized expensive calculation, report the executable,
input system, expected scale, outputs, runtime, and resources.

## Exit condition

The selected synthetic implementation is software-verified, the calculation protocol is
closed, resource bounds are reviewed, and any proposed external execution has separately
recorded authorization. This does not itself establish scientific validation.
