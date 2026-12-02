# Strain-dependent Si:P donor and spin-operator reduction

## Status

`PROPOSED CONTROLLED EXTENSION — NO STRAINED P:Si OR QUBIT EXECUTION AUTHORIZED`

This task records a semiconductor and quantum-mechanics companion to the
[strain-dependent superconducting reduction task](../strain-dependent-superconducting-operator-reduction/index.md).
It studies how an identified strained silicon donor parent might be reduced first to a
multivalley donor model and only later to hyperfine and donor-pair spin operators.

Si:P is already inside the v1 material scope, but the proposed qubit study is not already
selected by that scope. The authoritative primary P:Si branch is a neutral substitutional
P donor in a periodic supercell, collinear spin-polarized, scalar-relativistic, non-SOC,
with fixed approved host lattice vectors and relaxed internal coordinates. Its frozen
observables are donor bound-state energies, valley composition, localization/envelope
diagnostics, and impurity-operator norms. A strained lattice, isotopically enriched
28Si host, explicit 31P nuclear spin, interfaces, electric gates, donor pairs, hyperfine
operators, and Kane-style qubit Hamiltonians require separately reviewed controlled
branches.

## Phase map

| Phase | Scope | Current disposition |
|---|---|---|
| [Phase 0](phase-00-scope-and-physical-branch.md) | Relation to v1 P:Si, isotope/device scope, strain, state spaces, and observables | Unselected extension |
| [Phase 1](phase-01-strained-multivalley-parent.md) | Strained host valleys, donor parent, central-cell channels, and basis correlation | Six-valley research basis documented; strained parent absent |
| [Phase 2](phase-02-valley-orbit-reduction.md) | Exact retained/complementary valley-orbit spaces and selected reduction | Projection framework exists; donor reduction absent |
| [Phase 3](phase-03-hyperfine-operator.md) | Electron--nuclear spin space and contact/anisotropic hyperfine operators | Outside current v1 operator outputs |
| [Phase 4](phase-04-donor-pair-exchange-and-spin.md) | Two-donor orbital problem, singlet/triplet exchange, and spin Hamiltonian | Donor-pair parent absent |
| [Phase 5](phase-05-implementation-verification-and-evidence.md) | Software ownership, independent verification, evidence, and execution gates | Planning only |

## Scientific reduction ladder

```text
matched pristine-Si and neutral P:Si Kohn--Sham/Wannier parents
    -> aligned P-induced atomistic impurity operator
    -> six-valley anisotropic donor/envelope representation
    -> strain-dependent valley-orbit donor model
    -> separately derived hyperfine operator for one donor
    -> separately derived two-electron donor-pair spectrum
    -> spin Hamiltonian with admitted A and J parameters
```

Each arrow is a distinct state-space identification or reduction. A six-by-six valley
matrix does not directly produce a two-qubit Hamiltonian.

## Literature anchors

These bibliography leads are retained from the earlier plan. Their primary texts
and numerical qualifiers have not been rechecked for this documentation batch;
protocol-level attribution and parameter selection remain pending.

- Kohn and Luttinger, donor states in multivalley silicon
  ([Phys. Rev. 98, 915 (1955)](https://doi.org/10.1103/PhysRev.98.915)).
- Kane, donor nuclear-spin quantum-computer proposal
  ([Nature 393, 133 (1998)](https://doi.org/10.1038/30156)).
- Koiller, Hu, and Das Sarma, strain and donor exchange
  ([Phys. Rev. B 66, 115201 (2002)](https://doi.org/10.1103/PhysRevB.66.115201)).
- Gamble *et al.*, multivalley donor effective-mass calculations
  ([Phys. Rev. B 91, 235318 (2015)](https://doi.org/10.1103/PhysRevB.91.235318)).
- Usman *et al.*, strain/electric-field control of donor hyperfine coupling
  ([Phys. Rev. B 91, 245209 (2015)](https://doi.org/10.1103/PhysRevB.91.245209)).
- Voisin *et al.*, valley population in strained silicon
  ([Mater. Quantum Technol. 2, 025002 (2022)](https://doi.org/10.1088/2633-4356/ac5d1d)).

These sources motivate separate model branches. They do not select this project's
parameters, DFT protocol, strain range, central-cell model, or qubit claims.

## Immediate recommendation

Start with a synthetic six-valley single-donor control with exact symmetry and analytic
references. Do not infer hyperfine or exchange from its eigenvalue splitting. Add the
single-donor spatial envelope and hyperfine operator next; add a two-donor interacting
parent only after the one-donor branch is independently verified.
