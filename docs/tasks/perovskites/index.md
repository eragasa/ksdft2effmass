# Perovskites: research directions and computational readiness

## Status

`PROPOSED — TOPIC, MATERIAL, OBSERVABLE, AND COMPUTATIONAL PROTOCOL UNSELECTED`

This task records the discussion of three possible perovskite research directions
and the work needed to turn one into a bounded proposal and computational study.
It does not select a material, crystal structure, magnetic state, functional,
pseudopotential, Hubbard parameter, strain range, reduction method, or execution
protocol. No calculation or scientific acceptance is authorized by this note.

The current [physical reference specification](../../../specification/ksdft2Effmass.physical-specification.v1.md)
scopes the v1 material program to pristine silicon and substitutional P:Si/B:Si.
Perovskites require a separately reviewed scientific branch, not an implicit
extension of silicon settings or acceptance gates. Specified spin/SOC requirements
for silicon dopant branches do not establish a demonstrated perovskite workflow.

## Readiness assessment

**A narrowly scoped proposal can be developed now. A validated magnetic-perovskite
prediction workflow has not been established by the evidence reviewed in this
discussion.** The main remaining gap is material-specific computational physics
and its validation, not completion of every general mathematical exposition audit.

Useful existing foundations include:

- reproducible input and provenance practices;
- explicit numerical, scientific, and human acceptance boundaries;
- comparison of both spectra and represented operators;
- basis, gauge, energy-reference, symmetry, and reduced-Hamiltonian reasoning; and
- distinguishing a failed numerical search from a physical impossibility result.

Those foundations do not demonstrate observable-specific convergence, reliable
magnetic ground states, spinor/SOC extraction, or validated magnetic parameters
for the proposed compounds. Passing software tests and reviewing mathematical
source correspondence do not supply that evidence. Quantum ESPRESSO and
Wannier90 retain their electronic-structure and localization ownership; this
project must qualify its selected input, artifact, observable, and reduction
path rather than reimplement those engines.

No percentage-complete claim, numerical result, runtime estimate, or publication
schedule is assigned before a material, observable, computational scale, and
available resources are known.

## Candidate directions

| Direction | Assessment for a first study | Additional scientific obligations |
|---|---|---|
| **1. Defect-induced magnetism or superparamagnetism in lead-free double/2D perovskites** | Largest gap if the promised result is superparamagnetism. A narrower defect-energetics/local-moment study may be more manageable. | Defect identities and charge states, chemical-potential stability region, structural/spin alternatives, supercell and electrostatic finite-size convergence, and a justified electronic-structure treatment. Superparamagnetic claims additionally need evidence or models of collective magnetic entities and thermal relaxation/blocking. |
| **2. Strain and spacer engineering of magnetic layered perovskites** | Most practical entry into magnetism if restricted to one material, one strain mode, and one primary observable. | Competing magnetic configurations, justified correlation treatment, SOC where needed, structural response, and convergence of small exchange/anisotropy energy differences. Organic spacers introduce dispersion, hydrogen-bonding and conformational issues beyond a simple inorganic monolayer benchmark. |
| **3. Chiral hybrid perovskites for spintronics/optoelectronics** | Strongest conceptual fit to Hamiltonian reduction if narrowed initially to symmetry-constrained SOC Hamiltonians and spin texture. | Authenticated chiral structures, structural relaxation and symmetry checks, spinor calculations, physical-spin observables, matched coordinate/basis conventions, and validated reduction. CISS, magnetic order, and optical response are separate extensions, not automatic consequences of spin splitting. |

**Recommendation, not selection:** choose Topic 2 for a focused first magnetism
pilot, or Topic 3 for the closest connection to the operator-reduction program.
Defer a broad promise of defect-induced *superparamagnetism*. Do not combine all
three directions into the first deliverable.

## Physical claims that must remain distinct

- A spin-polarized defect calculation or local magnetic moment does not establish
  superparamagnetism. Blocking and relaxation depend on collective behavior,
  energy barriers, temperature, and observation timescale.
- Magnetic anisotropy energy is not, by itself, a demonstration of finite-
  temperature magnetic order. Exchange interactions and an appropriate thermal
  model or experimental evidence remain relevant.
- Rashba–Dresselhaus spin splitting can occur without magnetic order. It does not
  establish CISS; spin-selective transport requires its own device/interface and
  transport assumptions, controls, and evidence.
- A chiral organic cation does not automatically establish significant inorganic
  structural chirality or a particular spin texture.
- Pauli matrices in a two-band representation need not represent physical electron
  spin. A spin-texture reduction must retain and test the physical-spin operators,
  not merely match Hamiltonian eigenvalues.
- Ground-state DFT bands do not alone validate excitonic spectra, circularly
  polarized emission, or quantitative optoelectronic performance.

## Literature starting points and corrections

The discussion included a suggested reading list. Only the representative sources
below were described as spot-checked in the earlier discussion. Their primary
texts have not been reverified for this planning-document integration; this is
**not a completed bibliography or methods audit**. The summaries remain reading
leads for protocol review, not authenticated methods or results of this project.

| Previously listed source; primary-text review pending | Reported scope and limits to check |
|---|---|
| Cha et al., *Superparamagnetism of Green Emissive Cs4PbBr6 Zero-Dimensional Perovskite Crystals*, ACS Energy Letters (2020), [DOI: 10.1021/acsenergylett.0c00964](https://doi.org/10.1021/acsenergylett.0c00964) | Reports experimental magnetic behavior and defect-related DFT support. **Cs4PbBr6 contains lead and is a zero-dimensional system**, not a lead-free double/2D perovskite benchmark. An isolated calculated moment would not reproduce the full experimental claim. |
| Webster and Yan, *Strain-tunable magnetic anisotropy in monolayer CrCl3, CrBr3, and CrI3*, Physical Review B 98, 144411 (2018), [DOI: 10.1103/PhysRevB.98.144411](https://doi.org/10.1103/PhysRevB.98.144411), [arXiv:1809.08725](https://arxiv.org/abs/1809.08725) | Useful strain/magnetic-anisotropy methodology benchmark. These are chromium trihalides, **not hybrid perovskites**. Their numerical settings and material conclusions must not be transferred without review. |
| Jana et al., *Organic-to-inorganic structural chirality transfer in a 2D hybrid perovskite and impact on Rashba-Dresselhaus spin-orbit coupling*, Nature Communications 11, 4699 (2020), [DOI: 10.1038/s41467-020-18485-7](https://doi.org/10.1038/s41467-020-18485-7) | Connects structural chirality and predicted SOC spin splitting in lead-based hybrids. Its FHI-aims dispersion-corrected structural and hybrid-DFT+SOC electronic calculations are not an already qualified Quantum ESPRESSO protocol, proof of magnetic order, or a lead-free demonstration. |
| Liu et al., *Unconventional Spintronics from Chiral Perovskites*, Advanced Functional Materials, e09127 (2025), [DOI: 10.1002/adfm.202509127](https://doi.org/10.1002/adfm.202509127), [arXiv:2507.02060](https://arxiv.org/abs/2507.02060) | Provides an effective-Hamiltonian and symmetry-oriented starting point for zero-net-magnetization spintronics. The abstract explicitly identifies remaining questions about spin-polarized carrier generation across interfaces; a proposed contribution to CISS is not an authenticated transport mechanism for this project. |

Other suggestions from the discussion are retained as **unverified reading leads**:

- *Role of Defects in the Paramagnetism of Fe-doped Cs2AgBiBr6 Double Perovskite*
  (suggested as an arXiv/2026 source).
- *First-Principles Calculations of Defects in Metal Halide Perovskites: A
  Performance Comparison of Density Functionals* (suggested as arXiv/2021).
- *Thermodynamic Stability and Defect Chemistry of Cs2AgBiBr6*.
- *Chemical Control of Magnetic Ordering in Hybrid Fe–Cl Layered Perovskites*.
- *Strain Propagation in Layered Two-Dimensional Halide Perovskites*.
- *Exploring Rashba Spin-Splitting and Optoelectronic Properties in Lead-Free 2D
  Chiral Hybrid Perovskite (R-/S-/racemic-NEA)2SnI4*.
- *Chiral Metal Halide Perovskites: Focus on Lead-Free Materials and
  Structure-Property Correlation*.

Before citing these leads, establish the exact title, authors, year, DOI or
versioned preprint, material/phase, and the actual computational and experimental
claims. Do not inherit the original suggested year, venue, or methodological
summary as verified fact. Unverified does not mean disproved or nonexistent.

## Proposed readiness milestones

### 1. One-material feasibility protocol

Select one direction, one chemical composition/phase and one primary observable.
Distinguish a periodic layered hybrid crystal from an isolated monolayer; vacuum,
strain and structural conventions cannot be copied between them by name alone.
Obtain an authoritative structure with provenance, including treatment of organic
hydrogens, disorder, chirality, and measurement conditions where relevant.

Record the proposed functional, dispersion/correlation treatment, relativistic
and magnetic conventions, pseudopotential suitability, competing magnetic states,
and convergence plan for review. No values or artifacts are selected here. In
particular, do not copy a Hubbard parameter or silicon pseudopotential policy into
an unrelated material without applicable scientific authority.

### 2. Reproduce one published benchmark

Demonstrate the selected structural, spin-polarized/SOC, and observable extraction
route on a well-characterized reference before claiming a new material prediction.
A chromium-trihalide reference can be a methodology control without becoming the
perovskite proposal's target. For a cross-code comparison, declare differences in
basis, relativistic treatment and approximations; do not promise bitwise or exact
numerical agreement with an all-electron literature calculation.

Define acceptance criteria and independent controls before the benchmark. Keep
literature values, newly calculated values, and synthetic controls distinct.

### 3. Establish observable-specific convergence

Converged total energy does not automatically mean converged anisotropy energy,
exchange parameters, spin splitting or spin expectation values. Set the numerical
uncertainty target relative to the selected signal, and assess sensitivity to
structural and electronic approximations separately.

For a spin/SOC study, plan appropriate SOC-on/off and symmetry controls. Compare
enantiomers only after matching axes, reciprocal coordinates, basis and the
axial-vector transformation of spin. Define how degeneracies and band tracking
are handled rather than comparing arbitrary eigenvector spin labels.

### 4. Add the new scientific question, then reduction if useful

A material study need not use a reduced Hamiltonian immediately. Once the parent
benchmark is established, introduce the selected strain, spacer or defect question
under its own reviewed protocol. If reduction is an objective, define retained
spaces, spinor/basis/gauge conventions, energy reference, units, and the operators
whose matrix elements must survive reduction. Matching bands alone does not
validate physical-spin or optical operators.

Do not wait for exhaustive monograph coverage before drafting this bounded
protocol, but do not treat that documentation work as material qualification.

## Next deliverable and unresolved decisions

The [feasibility pilot scope](feasibility-pilot.md) defines bounded work packages,
deliverables, go/no-go criteria, and the execution-authorization boundary. Topic
and material selection remain open; adding the scope does not adopt a branch.

The next proposed deliverable is a **one-material feasibility protocol** containing:

1. a precise research question and bounded claim;
2. verified references and structure provenance;
3. one primary observable and a reproducible benchmark;
4. numerical convergence, approximation-sensitivity and independent-control plans;
5. required software/artifact interfaces and any missing spinor/observable support;
6. a resource and runtime estimate based on the actual system and hardware; and
7. explicit go/no-go criteria and the authorization boundary for calculations.

Before a proposal is called DOST-ready, check the actual call's requirements,
eligibility, facilities/collaborators, deliverables and budget. This discussion
makes no funding or feasibility guarantee.

The material, magnetic versus nonmagnetic spintronics objective, lead-free
requirement, crystal dimensionality, primary observable and implementation scope
remain unselected. No production Quantum ESPRESSO/Wannier90 execution, remote
computation, dependency change, publication, or scientific-setting change is
authorized by recording this discussion.
