# Phase 1a: Quantum ESPRESSO and Wannier90 provider pipeline

## Status

`PROPOSED — PROVIDER ADMISSION AND EXTERNAL EXECUTION NOT AUTHORIZED`

## Objective

Define how a future first-principles strain calculation would deliver an identified
Wannier Hamiltonian to the normal-state and reduction phases without reimplementing
Quantum ESPRESSO, Wannier90, or their generic parsers in KSD.

## Pipeline

```text
reference structure and strain request
    -> strained structure with explicit deformation and internal-coordinate policy
    -> Quantum ESPRESSO SCF
    -> Quantum ESPRESSO NSCF on the declared construction mesh
    -> pw2wannier90 interface artifacts
    -> Wannier90 disentanglement/localization
    -> identified real-space Hamiltonian blocks and basis metadata
    -> KSD provider admission and scientific correlation
    -> Phase 2 subspace partition
    -> Phase 3 selected reduction
```

This route stops at an admitted one-particle Wannier Hamiltonian. It does not by itself
produce screened interactions, a pairing kernel, a BdG Hamiltonian, or a transition
temperature.

## Ownership

Quantum ESPRESSO and Wannier90 own electronic-structure and localization calculations.
Reusable execution, file-format parsing, and provider artifact mechanics belong to
`projectkoios-simulations`. In particular, the existing Project Koios Wannier90 owners
for Hamiltonian blocks, localization, unitary matrices, disentanglement matrices,
neighbor lists, and artifacts should be consumed rather than recreated under
`ksdft2effmass`.

KSD owns:

- the strain-study identity and exact scientific request;
- basis/state-space admission into the selected reduction;
- correlation among the structure, SCF, NSCF, interface, localization, and Hamiltonian
  artifacts;
- units, energy reference, Fermi-level interpretation, and geometry identity used by
  downstream comparisons;
- reduction, verification, evidence, and scientific interpretation.

This task selects no VASP, WannierBerri, or Pymatgen route. It makes no claim
that capabilities elsewhere are absent or qualified for this study. Adding or
replacing a dependency requires separate human authorization and an ownership
review. A convenient third-party parser is not sufficient reason to duplicate or bypass
the canonical Project Koios provider owner.

## Strained first-principles request

For every strain point, a future request must explicitly retain:

- reference structure identity and deformation tensor/gradient;
- lattice-vector and fractional/Cartesian coordinate conventions;
- affine versus relaxed internal coordinates;
- pseudopotential, exchange--correlation, spin, SOC, charge, and occupation conventions;
- cutoffs, SCF/NSCF meshes, tolerances, and convergence status;
- software and executable identities;
- Wannier projections, frozen/outer windows, rank, construction mesh, and localization
  controls; and
- the exact relationship to the unstrained reference.

Changing any of these settings across strain is a scientific protocol change unless the
protocol explicitly defines the change.

## Provider admission for `wannier90_hr.dat`

Reading `wannier90_hr.dat` is not sufficient admission. The downstream representation
must also identify:

- the ordered Wannier basis and orbital/site labels;
- lattice-vector convention and integer displacement ordering;
- Hamiltonian energy units and scalar energy zero;
- degeneracy weights and Hermitian conjugate block pairing;
- spinor or scalar matrix structure;
- Wannier90 seed and provenance correlation;
- completeness of the expected displacement inventory; and
- the exact structure and strain point to which the blocks belong.

A KSD adapter must fail closed when basis identity, units, geometry, artifact lineage, or
energy reference is absent. It must not infer a structured basis from matrix dimension,
filenames, or orbital-count expectations.

## Memory and evaluation boundary

The parser should produce sparse or block-indexed real-space Hamiltonian data rather
than materializing an unnecessary dense supercell matrix. Bloch evaluation should use
reviewed finite-periodic Fourier mechanics and preserve the ordered displacement and
basis identities. Construction and withheld evaluation meshes remain distinct
calculation roles.

## External execution boundary

No production Quantum ESPRESSO or Wannier90 execution is authorized by this task. Before
an authorized calculation, report the executable, input structure, strain inventory,
pseudopotentials, cutoffs, meshes, expected output artifacts, runtime, storage, and
compute resources. Do not silently substitute VASP or another provider.

## Required tasks

- [ ] Review the exact `projectkoios-simulations` Wannier Hamiltonian and provenance
      contracts available to KSD.
- [ ] Define a fail-closed KSD provider-admission record with structured basis identity.
- [ ] Define strain-point artifact correlation from structure through Hamiltonian blocks.
- [ ] Define unit, energy-reference, displacement, and Hermiticity checks.
- [ ] Add synthetic provider fixtures before considering external execution.
- [ ] Add independent reconstruction of selected Bloch matrices from admitted blocks.

## Exit condition

A synthetic, non-executing fixture can be admitted into an exact basis and geometry,
reconstructed independently, and rejected when any required provider identity is
missing or inconsistent. This does not authorize or validate a first-principles strain
calculation.
