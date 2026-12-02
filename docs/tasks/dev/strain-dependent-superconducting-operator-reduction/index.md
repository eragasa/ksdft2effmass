# Strain-dependent superconducting operator reduction

## Status

`PROPOSED — SCIENTIFIC SCOPE, REDUCTION METHOD, AND MODEL CLASS UNSELECTED`

This task records a possible methodology for connecting a prescribed macroscopic strain
to a reduced superconducting effective Hamiltonian. It is a planning surface only. It
does not adopt a material, pairing mechanism, downfolding method, numerical protocol,
scientific claim, dependency, or execution authorization.

The authoritative v1 physical program remains pristine silicon and substitutional P:Si
and B:Si under
[`specification/ksdft2Effmass.physical-specification.v1.md`](../../../../specification/ksdft2Effmass.physical-specification.v1.md).
That program uses Kohn--Sham one-particle parents and does not define a superconducting
many-body or Bogoliubov--de Gennes parent. A superconducting extension must therefore be
reviewed as a new scientific model family rather than inferred from the silicon program
or the existing synthetic strain controls.

## Phase map

| Phase | Scope | Current disposition |
|---|---|---|
| [Phase 0](phase-00-scope-inputs-and-conventions.md) | Target model, input route, basis, units, strain convention, and implementation mode | Unselected |
| [Phase 1](phase-01-strained-normal-state-parent.md) | Structural deformation, basis correlation, hopping/onsite response, and the normal-state parent | Rank-two synthetic donor exists; superconducting parent absent |
| [Phase 1a](phase-01a-qe-wannier90-provider-pipeline.md) | Optional Quantum ESPRESSO/Wannier90 artifact route into an admitted one-particle parent | Provider admission and external execution unselected |
| [Phase 2](phase-02-subspace-partition.md) | Exact \(P/Q\) state spaces, projectors, block operators, and strain correlation | Projection/compression mechanics exist; superconducting partition absent |
| [Phase 3](phase-03-operator-reduction.md) | Compression, Feshbach--Loewdin, Schrieffer--Wolff, Wannier, or fRG method selection | Formal downfolding documented; method implementation unselected |
| [Phase 4](phase-04-pairing-and-symmetry.md) | Effective four-fermion vertices, Nambu/BdG representation, and strained point-group channels | Not implemented |
| [Phase 5](phase-05-gap-equation-and-observables.md) | Linearized BCS/Eliashberg problem, \(T_c\), order-parameter symmetry, and bounded observables | Not implemented |
| [Phase 6](phase-06-implementation-verification-and-evidence.md) | Software ownership, independent verification, resources, lifecycle, and evidence | Not selected |

Every phase is gated by the preceding scientific contracts. A later formula must not be
implemented by silently choosing missing basis, interaction, symmetry, energy-reference,
or state-space conventions.

## Current capability summary

The existing periodic rank-two development calculations provide synthetic rhombic and
Bain geometry paths, M0 geometry-only controls, M1 frozen-parent controls, and an M2
exponential radial hopping response. The arbitrary-finite-rank strain contexts are less
complete: the dedicated
[periodic-2D rank-N strain context](../../../../calculations/periodic2d_rankN_strain/protocol-selection.md)
remains protocol-unselected, while the
[periodic-3D rank-N strain context](../../../../calculations/periodic3d_rankN_strain/protocol-selection.md)
selects Bain geometry plus M0/M1N semantics but no executable strain calculation.
These strain boundaries do not deny the separate fixed-geometry rank-N software.

The source tree provides finite-dimensional parent/retained-space contracts,
projection/compression in selected workflows, represented-operator comparison,
Wannier/Fourier representation, hopping locality, and support truncation. The formal
energy-dependent effective operator

\[
H_{\mathrm{eff}}(E)=H_{PP}+H_{PQ}(E-H_{QQ})^{-1}H_{QP}
\]

is documented in
[`docs/research/ksdft2Effmass.02.md`](../../../research/ksdft2Effmass.02.md).
These planning notes do not establish an admitted Feshbach--Loewdin,
Schrieffer--Wolff, fRG, Nambu/BdG, pairing-kernel, or gap-equation workflow for this
new family. Available implementations and their applicability must be inspected
before implementation; this is not an exhaustive installed-software survey.

## Methodology boundary

The candidate methods in Phase 3 are not interchangeable names for one operation:

- projection/compression discards the complementary sector;
- Feshbach--Loewdin downfolding retains an energy-dependent resolvent correction;
- Schrieffer--Wolff constructs a perturbative unitary block diagonalization;
- Wannier projection/disentanglement/localization selects and represents a one-particle
  subspace and must remain distinct from many-body interaction downfolding; and
- fRG integrates many-body vertices along a cutoff flow and requires a substantially
  different state, truncation, and verification model.

The first implementation must select one coherent path rather than presenting these as
runtime alternatives behind a shared facade.

## Recommended first path

Begin with an explicitly synthetic finite-rank normal-state tight-binding parent and a
prescribed BdG pairing control in Python. This can establish strain/basis correlation,
\(P/Q\) ownership, Nambu conventions, symmetry reduction, and independent verification
without making a material or first-principles claim.

A later [Quantum ESPRESSO/Wannier90 provider route](phase-01a-qe-wannier90-provider-pipeline.md)
would consume reviewed Project Koios artifacts and require separate authorization for
production external calculations. This plan does not adopt a VASP, WannierBerri,
Pymatgen, or Julia route. Any provider capabilities elsewhere do not establish
admission for this study; additions or dependency changes require review and
applicable authorization.

## Candidate validation tracks

Two material-linked tracks are recorded without selecting either one:

- [strained Sr2RuO4 and its synthetic 2D three-orbital control](candidate-2d-sr2ruo4.md);
- [strained FeSe and its synthetic 3D three-orbital control](candidate-3d-fese.md).

The synthetic models are software and methodological controls. Sr2RuO4 is a demanding
quasi-two-dimensional material validation target, while FeSe is a still more complex
three-dimensional, nematic, correlated target. Neither material is treated as a clean or
unassailable benchmark, and neither route authorizes DFT/Wannier execution.

The normal-state validation ladder must establish basis-identified provider fidelity,
van Hove or Fermi-surface diagnostics, and reduction residuals before adding an
interaction model. A density-of-states peak does not by itself define or validate an
effective pairing interaction.

The separate
[strain-dependent Si:P donor and spin-operator task](../strain-dependent-silicon-donor-operator-reduction/index.md)
provides a semiconductor and quantum-mechanics comparison. It intentionally does not
reuse superconducting pairing state spaces, interactions, observables, or validation
criteria.

## Scientific corrections retained by this task

Canonical fermionic creation and annihilation operators are not numerically "scaled" by
strain. Strain changes structural coordinates, Hamiltonian coefficients, and potentially
the correspondence between basis states. The canonical anticommutation relations and
exact ordered basis identity remain explicit contracts.

Likewise, a one-particle strained Hamiltonian does not by itself contain Cooper pairing,
charge-density-wave competition, screened interactions, or a transition temperature.
Those require a declared interaction model and a separate reduction and solution layer.

## Immediate decisions

Before Phase 1 implementation, select:

1. a fully synthetic control or one reviewed candidate material track;
2. the normal-state parent and interaction model;
3. the crystal symmetry and admitted strain tensors;
4. the initial reduction method;
5. prescribed versus self-consistent pairing; and
6. analytical/symbolic design versus an automated Python calculation.

No superconducting calculation package should be created until these choices form one
reviewed protocol. No scientific or external calculation is authorized by this task.
