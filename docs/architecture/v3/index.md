# Source package ownership

This document records where maintained Python code belongs today. It is derived from
`python/src/ksdft2effmass/` and does not authorize a package migration, compatibility
layer, or new framework.

Selected package, module, and class contracts are documented in the canonical
[`ksdft2effmass` source mirror](ksdft2effmass/index.md). Prospective pages there are
explicitly labeled and do not claim implemented or supported source.

## Ownership map

| Package | Owns | Does not own |
|---|---|---|
| `operators` | KSD Hamiltonian wrappers, spectral subspaces, operator compression, residual policy, operator records, compatibility, matrix comparison, and the retained complex-Hermitian sparse solver boundary | Generic quantities, matrix verification, real-symmetric spectral decomposition, state-space ownership, lattices, Bloch paths, hopping models, scientific campaigns, or external calculators |
| `spaces` | Prospective finite state-space and subspace identities, injections, and intrinsic invariants; the initial documented leaf is the analytical trial subspace | Hamiltonians, operator reduction, scientific model construction, or experiment composition |
| `solidstate` | Concrete lattice, reciprocal-path, boundary-twist, band-frame, hopping, Wilson-loop, and finite-lattice operator APIs, including the existing 1D alignment and transport actions | Cross-dimensional alignment and transport role definitions, generic matrix utilities, or campaign policy |
| `gauge_alignment` | [Alignment roles and conventions](ksdft2effmass/scientific-operation-taxonomy.md#gauge-alignment) for choosing or assessing an action between frames | Applying an already supplied gauge field or selecting a transport route |
| `gauge_transformation` | [Sampled unitary fields and finite-rank Givens constructions](ksdft2effmass/scientific-operation-taxonomy.md#gauge-transformation) | Fitting an action from frame overlaps or assessing route closure |
| `frame_transport.base` | [Transport roles](ksdft2effmass/scientific-operation-taxonomy.md#frame-transport) for analyses along ordered routes | A common numerical backend, a pointwise fitting objective, or mesh-specific closure policy |
| `model_systems` | Controlled physical and mathematical systems, shared finite-domain geometry, exact solutions, finite representations, and model-specific comparisons | General-purpose analysis, campaign authority, or external-tool integration |
| `analysis` | Calculator-independent scientific analyses, model-adequacy calculations, and quantities of interest | Model definitions, campaign orchestration, native file formats, or execution authority |
| `campaigns` | Project-specific composition of declared inputs, analyses, verification, retained results, and campaign serialization | Reusable mathematics already owned by `operators`, `solidstate`, or `analysis` |
| `models` | KSD nominal scientific-model identity and dimension-neutral model-family contracts | Periodic dimension, retained-rank, campaign, provider, serializer, or acceptance policy |
| `periodic1d`, `periodic2d`, and `periodic3d` | Dimension- and rank-owned nominal models plus dimension-specific controlled-model capabilities and deliberate family APIs | Generic operator, lattice, workflow, provenance infrastructure, or a universal scientific result layout |
| `periodic` | Dimension-neutral periodic-model role and spatial-dimension vocabulary plus explicitly imported supporting catalogs | Dimension/rank model ownership, provider model integration, representation frameworks, or campaign execution |
| `calculators` | Calculator-facing requests and calculator-independent execution contracts | Native-format decoding or campaign acceptance policy |
| `integration` | Native calculator/file-format adapters such as Quantum ESPRESSO and Wannier90 integration | Generic scientific analysis or workflow policy |
| `workflows` | Calculator-independent task, workflow, gate, run-state, and execution-authority contracts | Scientific algorithms and native external-tool behavior |
| `provenance` | Portable artifact, execution, lineage, and external-tool provenance records | Scientific validity or campaign-specific result meaning |
| `serialization` | Re-exports the Project Koios JSON contract and string-wire enum bases; owns KSD scientific-value normalization, mapping byte actions, and final typed-record boundaries | Domain schemas, filesystem persistence, provenance policy, or scientific interpretation |
| `certifications` | Proposition-specific typed certification records, exact endpoint decisions, and producer/verifier artifact correlation | Scientific analyses, numerical engines in general, parallel JSON schemas, scientific validation, or human acceptance |
| `visualizations` | Domain-neutral visualization projection serialization, figure composition contracts, PNG admission, authentication mechanics, and closed-inventory enforcement | Family scientific projections, plot inventories, calculation paths, scientific interpretation, or publication policy |
| `structures` | Atomic periodic-structure records | Finite represented matrices or lattice-model calculations |
| `electronic_structure` | General electronic-structure sampling records | Calculator execution or campaign composition |

## Repository-tree boundary

The three similarly named source areas have different roles:

- `python/src/ksdft2effmass/campaigns/` owns importable campaign definitions,
  calculations, result records, verification, schemas, and serialization.
- `experiments/` owns protocols, declared parameter selections, thin executable and
  plotting entry points, and lifecycle-appropriate outputs. New or mutable experiments
  must not contain a second installable implementation package or an experiment-local
  dependency lock. Tests for installed campaign behavior belong under `python/tests/`.
  An immutable retained version may preserve hash-bound source and lock bytes as part of
  its evidence package; that exception is not a template for new development.
- [`calculations/`](calculations/implementation.md) is an inventory of retained or
  historical calculation packages. Its implementation contract defines the target
  staged execution-package layout and the boundary between pre-arXiv execution identity
  and publication versioning. Hash-bound executable files are evidence bytes and are
  not rewritten merely to match current source organization. New reusable behavior is
  not added there. An unsealed calculation that is migrated uses installed library
  behavior and retains only thin calculation-specific entry points.

There is no top-level `campaigns/` source tree. In repository documentation,
“campaign library” means `python/src/ksdft2effmass/campaigns/`.

The QHO1D, PIAB1D, and Mathieu1D vertical slices are owned directly by
`model_systems/qho1d/`, `model_systems/piab1d/`, and `model_systems/mathieu1d/`. All
three successors use typed root records, independent reference analyzers, and
authenticated visualization data. The
[Periodic1D rewrite plan](ksdft2effmass/periodic1d/index.md) adopts those behavioral
boundaries family by family while keeping scalar, composite, admissible-set, and
higher-rank scientific families separate. QHO1D's
former JSON-authored `study/` predecessor was removed after migration; Mathieu1D's
installed `study/`, calculation-local package, predecessor runs, input, and schemas were
also retired after direct replacement; and PIAB1D's flat wires, installed `study/`,
custom adapters, duplicate report, predecessor tests, and now-orphaned generic study base
were removed after a separate compatibility audit. `QHO1D` and `Piab1d` are
intentionally dimension-specific names; a plain `QHO` or `PIAB` owner is reserved for a
future implementation with a reviewed dimension-neutral contract. The QHO1D, PIAB1D,
and Mathieu1D composition roots are consolidated under `calculations/qho1d/`,
`calculations/piab1d/`, and `calculations/mathieu1d/`. All three implement direct
calculate → verify → render successors. Each calculation owner also owns its paths,
provenance, verification composition, plots, and technical report. The former top-level `campaigns/qho1d/` and `campaigns/piab1d/` packages are not
retained as compatibility facades. Reusable finite-operator analyses live under
`analysis/operators/`. Research-monograph documentation points to the canonical
calculation rather than owning another implementation or calculation tree. The
`campaigns.research_monograph` root retains only unrelated bounded adapters still
required by their calculation owners.

## Placement rule

Before creating a package or module, identify a current caller and use the narrowest
existing owner:

1. Put representation-independent matrix behavior in `operators`.
2. Put finite state-space and subspace identities, injections, and intrinsic invariants
   in `spaces` when they are independent of one represented operator.
3. Put controlled physical or mathematical systems and their finite realizations in
   `model_systems`.
4. Put lattice-, Bloch-, frame-, gauge-, or hopping-specific behavior in `solidstate`.
5. Put reusable scientific interpretation in `analysis`.
6. Put an exact claim-bearing proposition and its enclosure-evidence contract in
   `certifications`; keep the scientific quantity with its analysis owner.
7. Put experiment or retained-result composition in the existing campaign/capability
   owner.
8. Put external syntax and tool adaptation in `integration`.
9. Put task/run state in `workflows` and evidence lineage in `provenance`.

Do not create a parallel `representation`, `representations`, `transformation`, or
`transformations` hierarchy merely to rename existing concepts. Introduce a new owner
only when a real caller cannot coherently use an existing one.

## Existing overlap

The tree contains both capability packages (`periodic1d`, `periodic2d`) and remaining
campaign packages (`campaigns/periodic_1d` and others). This is current
source state, not a template for duplication. New work stays with the established owner
of the edited capability. A later migration requires its own caller inventory and must
update supported imports directly rather than add a compatibility facade.

## YAGNI boundary

Do not add identities, registries, graph services, generic transformation bases,
serializers, schemas, or metadata aggregates until a maintained caller needs that exact
contract. Prefer deleting an unused abstraction over documenting it as future
architecture.
