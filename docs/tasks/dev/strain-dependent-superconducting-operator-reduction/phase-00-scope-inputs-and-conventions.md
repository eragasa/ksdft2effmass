# Phase 0: scope, inputs, and conventions

## Status

`UNSELECTED — BLOCKS ALL IMPLEMENTATION PHASES`

## Objective

Freeze one coherent scientific problem before defining strained operators or reduction
algorithms. This phase distinguishes an analytical software control from a material
calculation and records every identity needed to compare operators at different strain.

## Required decisions

### Input route

- [ ] **Synthetic analytical parent:** exact finite-rank formulas and synthetic
      interactions owned by the calculation protocol.
- [ ] **First-principles parent:** identified Quantum ESPRESSO and Wannier90 artifacts
      following the [provider pipeline](phase-01a-qe-wannier90-provider-pipeline.md),
      with reviewed admission, basis metadata, and provenance.
- [ ] **Other provider:** separately reviewed integration and dependency decision.

The recommended first route is a synthetic analytical parent. It exercises the operator
contracts without fabricating material parameters or requiring protected external
execution. The proposed
[Sr2RuO4 2D track](candidate-2d-sr2ruo4.md) and
[FeSe 3D track](candidate-3d-fese.md) separate those synthetic controls from later
material-validation routes.

### Model and state space

- [ ] Select the lattice dimension, direct lattice, basis offsets, and unstrained point
      group.
- [ ] Select orbital, sublattice, spin, valley, and optional Nambu degrees of freedom.
- [ ] Define one exact ordered basis identity; rank and string labels are insufficient.
- [ ] State whether the parent is one-particle, interacting, mean-field BdG, or a layered
      composition of those objects.
- [ ] State units, energy zero, chemical potential, temperature convention, and boundary
      conditions.
- [ ] Select the admitted strain tensors and their bounded domain.

### Implementation mode

- [ ] Decide whether Phase 1 begins as mathematical specification, symbolic derivation,
      automated Python software, or a staged combination.
- [ ] If symbolic work is required, define its authoritative output and correlation to
      numeric code; do not treat an unchecked notebook expression as a verifier.
- [ ] Keep Python as the initial automated implementation language unless a separately
      reviewed dependency and ownership decision selects another environment.

## Current non-donors

The silicon physical specification does not select a superconducting material or pairing
model. The rank-two rhombic/Bain strain coefficients are synthetic controls and do not
supply material electron--phonon parameters. The periodic rank-N fixed-geometry cases do
not automatically admit a continuous strain path.

## Exit condition

A reviewed model statement identifies the input route, physical or synthetic scope,
ordered basis, state spaces, units, energy reference, strain domain, symmetry, and
implementation mode. No downstream phase may infer any of these values.
