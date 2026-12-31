# Magnetic evidence at the Quantum ESPRESSO boundary

**Proposed design, not an implemented API.** The [scientific contract](../../../../../specification/magnetic-evidence/v1/index.md)
defines what can be inferred. The [Simulations adapter boundary](../integration/quantum_espresso/simulations_adapter_boundary/index.md)
continues to assign native input preparation, execution and parsing to Project
Koios Simulations. KSD owns scientific interpretation and correlation with a
specific calculation. No dependency change or execution follows from this page.

The first path uses a common signed spin axis, `nspin=2` and no spin–orbit
coupling (SOC). The `nspin=1` reference has no signed spin observations.
KSD owns the [Fe and Ni comparison design](../../../../research/magnetic-evidence-verification.md),
including magnetic cells, volume, competing trial patterns and the criteria
for comparing endpoints. Noncollinear and SOC requests are outside this path.

## Current limits

The following source audit is relative to KSD `ba88396509d41de5d581e27610142ad5429b40bf`
and its Simulations pin `841f5e34afd0a83c9a63da10c41a9d513c1caa80`.

| Boundary | What is available | What must not be inferred |
|---|---|---|
| Simulations [spin intent](https://github.com/eragasa/projectkoios-simulations/blob/841f5e34afd0a83c9a63da10c41a9d513c1caa80/src/python/projectkoios/simulations/dft/electronic.py#L143) | Unpolarized, collinear, noncollinear and SOC declarations | A declared mode does not guarantee QE translation. |
| [Resolved simulation](https://github.com/eragasa/projectkoios-simulations/blob/841f5e34afd0a83c9a63da10c41a9d513c1caa80/src/python/projectkoios/simulations/dft/pw/simulation.py#L103) | With bound pseudopotentials the pin requires the electron count minus the declared spin-channel difference to be even. | [Noncollinear and SOC declarations](https://github.com/eragasa/projectkoios-simulations/blob/841f5e34afd0a83c9a63da10c41a9d513c1caa80/src/python/projectkoios/simulations/dft/electronic.py#L237) require zero difference. An odd-electron SOC parent such as neutral B:Si therefore fails at resolution, before QE translation. This provider restriction does not change the frozen physical branch. |
| [QE SCF preparation](https://github.com/eragasa/projectkoios-simulations/blob/841f5e34afd0a83c9a63da10c41a9d513c1caa80/src/python/projectkoios/integrations/quantumespresso/pw/scf/preparation.py#L98) | Unpolarized or collinear; optional fixed channel difference and species-level starts | Different moments for one symbol beyond the configured equality tolerance are rejected. The preparer does not split one element into AFM types. The relaxation preparer separately rejects initial site moments. |
| [Native stdout](https://github.com/eragasa/projectkoios-simulations/blob/841f5e34afd0a83c9a63da10c41a9d513c1caa80/src/python/projectkoios/integrations/quantumespresso/outputs/pw_stdout.py#L322) and [SCF normalization](https://github.com/eragasa/projectkoios-simulations/blob/841f5e34afd0a83c9a63da10c41a9d513c1caa80/src/python/projectkoios/integrations/quantumespresso/pw/scf/data_extraction.py#L373) | Optional scalar total and absolute moments in Bohr magnetons per cell on the stream record; normalized total as collinear spin-channel electron difference | Last matching scalar lines and a convergence flag do not identify a final site-resolved iteration. A scalar difference is not a spinor vector. |
| KSD [neutral spectrum](../../../../../python/src/ksdft2effmass/ksdft/models.py) and [record v1](../../../../../specification/ksdft-plane-wave-calculation-record/v1/ksdft-plane-wave-calculation-record.schema.json) | Explicit `no_spin_resolved_arrays` | No implicit spin channels, moment array or magnetic classification. Unavailable is distinct from unpolarized. |

## Proposed flow and ownership

1. **Campaign:** declare a physical branch and intended observable, magnetic
   site map, constraints, initialization and comparison policy. Reference the
   provider spin treatment rather than duplicating it. Distinguish a requested
   seed from the applied one, including a restart that overrides the seed.
   Keep seed sensitivity separate from physical-branch comparisons under the
   [parameter-study contract](../plane-wave-parameter-studies.md).
2. **Provider and KSD admission:** verify that the prepared input represents
   the intent at the selected QE version. Reject unsupported requirements
   before execution. Use the existing input and artifact identities. Do not
   patch prepared bytes, turn off symmetry automatically, create fictitious
   chemical elements or bypass the provider with the loose input writer.
3. **KSD integration:** a pure adapter would consume typed provider observations
   and exact Workflow correlations. Match the operation, attempt, calculation
   stage, structure, site order, predecessor, source artifact identity and
   terminal iteration. A postprocessor must refer to the same parent state.
   Disagreement is a typed failure, not a search for a plausible output file.
4. **Kohn–Sham observations:** keep a separate immutable magnetic observation
   associated with the parent record. Preserve native units and convention,
   conversion identity, spin frame, measured components, missingness, source
   precision, method and convergence status. Preserve independent signed cell
   and site moments. Require evidence of a complete nonnegative partition of
   the same field before applying the site-sum and absolute-moment bounds.
   No QE imports in this layer.
   Do not modify the v1 spectrum or persist a new wire without schema review.
5. **Analysis:** compute diagnostics from compatible observations, not from
   input labels. Return values, policy identity, pattern assessment, comparison
   with intent and limitations separately. Campaign logic evaluates ensembles
   and scientific acceptance; Workflow owns retries, provenance and persistence.

For later persistence, bind exact input and output hashes, producer version,
parser contract, executable and pseudopotential identities, cell and chemical
site identifiers, type assignments, solver settings and restart ancestry.
Preserve applied fields, penalty parameters, achieved residuals and whether
reported energies include penalties. Compare energies only on like physical
branches or under an explicit comparison protocol. Large densities and
wavefunctions remain external to Git.

## QE 7.5 capability checks

The following are requirements for future admission, **not** claims that the
pinned provider already checks them. Official manuals consulted 2026-12-31:

- [Spin modes](https://www.quantum-espresso.org/Doc/INPUT_PW.html#id73):
  `nspin=1` is unpolarized; `nspin=2` is collinear. Do not admit `noncolin`
  or `lspinorb` enabled in this scope.
- [Initial versus fixed total](https://www.quantum-espresso.org/Doc/INPUT_PW.html#id49):
  reject simultaneous `tot_magnetization` and `starting_magnetization` for
  collinear QE. The pin renders these through independent branches. A fixed
  zero total does not prescribe opposite sublattice moments. Separate QE types
  are required for distinct same-element starts, with a stable site-to-type
  map and the same physical pseudopotential where specified.
- [Start encoding](https://www.quantum-espresso.org/Doc/INPUT_PW.html#id50):
  QE 7.5 interprets absolute values **at least one** as site moments, smaller
  magnitudes as fractions per valence electron. QE 7.2 and earlier allowed
  only the latter convention. The pin divides by valence and prints ten
  decimals. Check the rendered value, including rounding to zero or to either
  endpoint. Reject ambiguous or lossy representations outside policy; never
  silently rescale. The provider's species-equality tolerance is not a
  scientific threshold for magnetic order.
- [Constraints](https://www.quantum-espresso.org/Doc/INPUT_PW.html#id107):
  retain symmetry and restart settings, constraint mode, targets and `lambda`
  when applicable. Distinguish an atomic penalty from an exact population
  constraint. A seed used as an atomic penalty target has both roles.
- [Atomic reports](https://www.quantum-espresso.org/Doc/INPUT_PW.html#id110):
  `report` controls printing. An initial or intermediate report cannot replace
  a converged one. Require a verified extraction convention and site mapping.
- [Spin density](https://www.quantum-espresso.org/Doc/INPUT_PP.html#id7):
  `pp.x` quantity 6 gives the signed collinear density difference. Retain
  grid, cell volume, units, quadrature and site partition. A plot is not an
  integrated moment.
- [Atomic projections](https://www.quantum-espresso.org/Doc/INPUT_PROJWFC.html#id1):
  `projwfc.x` Löwdin populations depend on the orbital representation. Retain
  projector set, spin convention, [basis rotation and PAW options](https://www.quantum-espresso.org/Doc/INPUT_PROJWFC.html#id11).
  `pawproj` is PAW-only and not implemented for noncollinear calculations.
  Do not treat population differences as density integrals over disjoint sites.

## Implementation gates

Start with the [offline synthetic cases](../../../../research/magnetic-evidence-verification.md).
A real two-sublattice path requires provider support for type splitting and
source-bound final signed site data. Each postprocessor needs its own
admitted execution and provenance contract. A PM study needs a separately
reviewed ensemble protocol. None of these gates is satisfied by successful
serialization, an SCF exit code or this design.
