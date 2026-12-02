# Perovskite feasibility pilot scope

## Status and purpose

`PLANNING ONLY — TOPIC AND MATERIAL UNSELECTED; NO PILOT EXECUTION AUTHORIZED`

This task scopes the first feasibility pilot described in the
[research-direction discussion](index.md). It does not resolve the choice between
strain-dependent magnetism and chiral spin–orbit Hamiltonian reduction. Defect
energetics/local moments remain an alternative only if explicitly selected;
superparamagnetism is outside this pilot's claim scope.

The immediate deliverable is a reviewable **one-material feasibility protocol**,
not calculated preliminary results. Its question is:

> Can one identified material and one primary observable be studied reproducibly
> with an affordable, observable-converged parent calculation and an interpretable
> benchmark, before a broader campaign or optional operator reduction?

This is a proposed extension beyond the material scope of the
[physical reference specification](../../../specification/ksdft2Effmass.physical-specification.v1.md).
It neither modifies the silicon program nor inherits its scientific settings,
thresholds, acceptance decisions, or execution authority.

## Bounded study design

- **One selected direction, composition and crystallographic phase.** Distinguish
  a periodic layered crystal from an isolated monolayer. Record structural source,
  atom identities, dimensionality, axes and boundary conventions.
- **One primary observable.** Define its units, sign/normalization conventions,
  extraction route and required companion diagnostics before choosing settings.
- **One published reference case**, preferably for the selected material. If a
  different material is necessary as a methodology control, identify it separately:
  success on that control does not qualify the perovskite target.
- **One proposed perturbation axis**, if needed to test the intended research
  question. Select its baseline and test condition during protocol review, not
  here. A single comparison does not establish a trend, phase boundary or
  optimal strain/spacer/defect choice.
- **No broad screening or combined strain–spacer–defect search.** Required
  convergence sweeps, alternative structures/spin states and diagnostic controls
  are not waived by the small nominal study scope. Include them in the cost.
- **Reduction is optional and downstream.** First qualify the parent observable;
  add reduction only if it answers the selected question and has an explicit
  retained-space and observable-preservation contract.

### Observable branches: choose one, do not combine by default

| Possible branch | Initial observable and interpretation | Required distinction |
|---|---|---|
| Strain-dependent magnetism | Magnetic anisotropy energy **or** a specified exchange parameter, with competing magnetic states and moment diagnostics | Anisotropy is not a transition temperature; exchange requires a declared spin model, sign convention and identifiable energy-to-parameter mapping. |
| Chiral spin–orbit physics | A specified SOC splitting, with physical-spin texture and symmetry diagnostics as required companion outputs | Spin splitting is not magnetic order or CISS; a two-band pseudospin is not automatically physical electron spin. |
| Defect energetics/local moments, if selected instead | A specified defect formation energy **or** local-moment diagnostic, with charge/spin/structural alternatives appropriate to the claim | A moment is not superparamagnetism. Formation energies require compatible reference energies, chemical potentials and charge conventions; charged cases require an appropriate electrostatic correction/alignment strategy. |

No composition, observable, numerical value or branch in this table is adopted.
The previously listed literature anchors and unverified reading leads remain distinguished
in the [task index](index.md#literature-starting-points-and-corrections).

## Protocol work packages

### A. Scientific input and benchmark definition

Establish the exact literature identity and the result to reproduce. Obtain an
authoritative structure and record its phase/measurement conditions, hydrogen
positions, disorder, organic conformations and chirality where applicable. State
which idealizations are being made and what they exclude.

Define the target state space, magnetic/electronic alternatives, energy reference,
coordinate conventions and observable. For spin/SOC, include the physical-spin
operator convention, handling of degeneracies and band tracking. For enantiomer
comparisons, align axes and use the axial-vector transformation of spin rather
than assuming every plotted component simply changes sign.

**Deliverable:** a bounded claim, identified inputs and a benchmark comparison
contract. Missing structures or unverified citations remain open prerequisites,
not silently invented inputs.

### B. Parent method and artifact route

Propose and justify the exchange-correlation and dispersion/correlation treatment,
Hubbard treatment if applicable, relativistic pseudopotentials, spin/SOC settings,
structural relaxation constraints, occupations and sampling. State which choices
reproduce the literature and which deliberately differ. Cross-code agreement must
account for basis, relativistic and approximation differences rather than assume
bitwise or exact numerical reproduction.

Quantum ESPRESSO owns electronic structure and Wannier90 owns localization.
Project Koios Simulations owns engine integration and native-artifact extraction;
PhysKit owns reusable mathematics; KSD owns campaign and admission policy. Inspect
the actual input, spinor-output and observable interfaces needed by this branch:
engine support does not establish a supported, authenticated project data path.
Record missing capabilities without introducing dependencies or implementations.

**Deliverable:** a proposed method, input/output inventory and interface-gap list,
with every unselected setting visible. Do not transfer silicon settings or use a
Hubbard parameter from an unrelated compound without scientific justification.

### C. Convergence and independent controls

Specify acceptance tolerances before retained execution, with units and a reason
for their size relative to the target signal. No numerical tolerance is selected
by this task. Distinguish numerical/discretization error, parent-approximation
sensitivity, structural uncertainty and any later reduction error.

Plan the relevant cutoff, reciprocal-sampling, relaxation, occupation and
finite-size tests. Converged total energy alone is not evidence of converged
anisotropy, exchange, spin splitting or spin texture. If numerical uncertainty is
not sufficiently below the observable of interest, record the result as
inconclusive rather than force a physical conclusion.

Include branch-appropriate controls: alternative magnetic starting states and
configurations; SOC-on/off comparisons; symmetry checks before and after
relaxation; defect-size or charge controls; and an independently specified
extraction check. Controls must test the actual claim, not just engine exit status.

**Deliverable:** a convergence/control matrix and an independent-check plan.
Synthetic controls, literature values and future material calculations must be
labeled separately; none substitutes for the others.

### D. Resource estimate and authorization preflight

Estimate the full workload from the identified cell, atom/electron counts,
bands, meshes, spin/SOC treatment, structural alternatives and all required
controls. Record available hardware, memory/storage requirements, job count and
anticipated runtime with the basis and uncertainty of the estimate. These are
currently unknown; do not assign a schedule or affordability claim from the
silicon calculation scale alone.

Before any authorized expensive calculation, report the executable/version,
input system, expected outputs, scale and anticipated resources/runtime when
known. Production Quantum ESPRESSO/Wannier90 execution and any remote/cluster/cloud
computation require explicit human authorization. Protocol readiness is not that
authorization. No engine execution or new implementation is part of this
scope-recording task.

**Deliverable:** a resource estimate, reproduction plan and explicit execution
request for later human consideration, not an automatically launched pilot.

### E. Optional reduction follow-on

If the selected objective needs reduction, define the parent/retained spaces,
basis and gauge correspondence, rank, energy reference and validation points.
Identify the physical-spin or other observable operators that must be projected
and tested alongside the Hamiltonian. Band agreement alone does not establish
operator or response fidelity. Admission criteria must be defined for this new
branch rather than copied from silicon or inferred from mathematical proofs.

Keep this follow-on separate if the parent benchmark cannot yet be qualified.
Neither its implementation nor fitting/Wannier choices are selected here.

## Go/no-go criteria

The feasibility assessment is **not yet performed**. The following are proposed
review outcomes, not findings or authorizations:

| Outcome | Required interpretation |
|---|---|
| **Ready for protocol review** | One branch and claim are selected; structures/references, method, observable extraction, tolerances, controls and a credible resource estimate are documented. Remaining execution requires separate authorization. |
| **Needs information** | Missing inputs, software/data-path evidence, tolerances or resources prevent assessment. List the exact missing items; do not report feasibility as established. |
| **Rescope or stop** | The proposed claim needs physics outside the pilot, lacks a defensible benchmark, or cannot be resolved within the available numerical/resources envelope. This is a scope judgment, not proof that the material effect is impossible. |

After separately authorized execution, the retained benchmark must still meet its
predeclared observable-specific criteria before it supports a broader campaign.
A passed benchmark would establish only the bounded result under the declared
parent approximations, not universal material validation or application readiness.

## Completion boundary

This planning task is complete when a selected branch has a protocol covering
work packages A–D, a documented disposition of optional package E, and a human
review of its scope and resource request. The present document defines that work;
it does not claim those prerequisites are already satisfied.

Excluded claims and actions remain: superparamagnetic blocking, finite-temperature
magnetic order, CISS/device performance, excitonic optical performance, broad
materials screening, production or remote calculation, dependency changes,
publication, and modification of existing scientific gates. Any such extension
needs its own scope, evidence requirements and applicable authorization.
