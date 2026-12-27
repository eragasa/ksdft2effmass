# Cross-dimensional scientific-operation taxonomy

## Status

This page defines the first implemented nominal ownership layer for scientific
operations shared by rank-two 1D, rank-$N$ 1D, and rank-two 2D/3D studies. It does not
merge their requests, outcomes, retained records, verification scopes, or evidence
identities.

The broad scientific-operation roots remain intentionally interface-free abstract
marker classes. They admit implementations through inheritance, not through structural
attribute matching. Narrow action-role bases may additionally require only the common
scientific identity and execution surface shared by every admitted implementation.
Family classes continue to own their exact scientific fields and validation rules.

## Vocabulary and ownership

### Periodic-1D coordinate geometry

`ksdft2effmass.periodic1d.base.Periodic1DCapability` is the shared dimensional
contract for periodic-1D scientific capabilities. Its final `lattice_dimension`
property returns PhysKit `LatticeDimension.ONE`. It deliberately owns no lattice
period, physical unit, reciprocal convention, mesh, basis, gauge, translation
inventory, support policy, numerical algorithm, or wire format.

`Periodic1DCyclicRepresentativeInventory` and
`Periodic1DOrdinaryTranslationInventory` keep finite cyclic equivalence-class
representatives distinct from ordinary cell translations. A centered even cyclic
inventory contains one unpaired negative-Nyquist representative; converting it to an
ordinary inventory removes that class. A centered odd cyclic inventory has no Nyquist
class, so every representative maps to a distinct ordinary translation. Ordinary
inventories remain sorted, zero-containing, and conjugate-closed.
`Periodic1DSymmetricTranslationRange` provides the neutral integer interval underlying
both roles. `Periodic1DHoppingDiagnosticRangeInventory` states that an ordered range
inventory partitions unchanged coefficients for tail measurement only.
`Periodic1DSymmetricSupportInventory` separately stores candidate irreversible support
policies, each represented by `SymmetricRangeSupport1D` for retention of every
translation from $-R$ through $R$. The diagnostic and support inventories may contain
the same integer ranges but are not interchangeable types. None of these integer-index
values supplies a physical distance without explicit
`Periodic1DLatticeGeometry`.

`ksdft2effmass.periodic1d.Periodic1DLatticeGeometry` is an immutable scalar
snapshot of the one-dimensional lattice period. It reconstructs PhysKit
`DirectLattice1D` and `ReciprocalLattice1D` values and uses the latter for the
explicit conversion

\[
q = k/G, \qquad G = 2\pi/a_0.
\]

`Periodic1DReducedCoordinateConvention` nominally identifies the maintained 1D
families that calculate on the centered, half-open reduced coordinate $q$. The
coordinate is dimensionless, but the periodic model is not thereby required to use a
dimensionless direct lattice, energy unit, or operator unit. Its historical `a_0 = 1`
geometry is one explicit reduced-unit selection. New rank-first study specifications
must bind a separate `Periodic1DLatticeGeometry`, normally snapshotted from a caller-
selected PhysKit `DirectLattice1D`. The geometry always requires an explicit PhysKit
`PhysicalUnit` with length dimensionality. A magnitude-one atomic-unit choice is
represented as `a_0 = 1 bohr`, not as a unitless lattice. Action and mass scales remain
with the parent physical model rather than the geometry owner. Geometry is not inserted
into historical retained wires.

### Gauge alignment

`ksdft2effmass.gauge_alignment.GaugeAlignment` identifies retained-space gauge
alignment or an exact applicability boundary. The narrower
`GaugeAlignmentGroupIdentity` binds a closed transformation-group family to its finite
represented dimension. The current vocabulary contains the unitary family; its label is
computed as $U(r)$ rather than accepted as an unrelated free-form string. Group family
does not encode the inner product: Euclidean-unitary and future metric-unitary actions
share the unitary family but require different metric contracts and numerical objectives.
The current inner-product vocabulary declares `EUCLIDEAN`; orthonormality remains owned
by concrete frame and request contracts rather than being folded into that label.

`GaugeAlignmentAnalysisIdentity` validates that typed gauge-group identity, the ordered
alignment-sample count, action side, and inner-product convention shared by the narrower
`GaugeAlignmentAnalysisRequest`, `GaugeAlignmentAnalysis`, and
`GaugeAlignmentAnalyzer` role bases. Each role exposes final accessors for every identity
component; the identity itself is keyword-only so action and metric conventions cannot
be exchanged positionally. The analyzer delegates that identity from its bound request
and requires the concrete zero-argument `execute()` action. These bases do not
merge family-specific fields, solvers, tolerances, outcomes, or wires. The corresponding
`Periodic1DGaugeAlignmentAnalysisRequest`, `Periodic1DGaugeAlignmentAnalysis`, and
`Periodic1DGaugeAlignmentAnalyzer` bases inherit `Periodic1DCapability` and therefore
add only the exact one-dimensional lattice identity without selecting a default lattice,
solver, tolerance, or wire. The hopping-locality and support-truncation Periodic1D
bases inherit the same dimensional contract.

For the implemented column-frame convention $F\in\mathbb{C}^{d\times r}$, a
retained-space gauge acts from the right as $F\mapsto FU$. The generic `LEFT` vocabulary
does not assign $F\mapsto UF$ to that same type; a future left action must declare a
separately typed row-frame convention or an ambient-space action.

The rank-first Periodic1D alignment factory dispatches only on exact typed study
specifications. Every specification binds explicit `Periodic1DLatticeGeometry`:

- rank one returns an operator-trivial applicability action using the same typed
  unitary-group identity at represented dimension one and emits no duplicate numerical
  alignment channels;
- rank two delegates to the bounded composite-band $U(2)$ implementation; and
- rank $N$ delegates to the periodic-1D higher-rank analytic validation v1 four-alignment implementation with all numerical
  collaborators supplied explicitly.

The rank-two and rank-$N$ adapters preserve their historical calculation-result bytes.
The selected direct lattice remains study context rather than being injected into those
historical wires.

Rank ownership is extracted from the maintained concrete gauge-alignment leaves rather
than imposed from a speculative generic hierarchy. Periodic-2D and Periodic-3D rank-two
and rank-$N$ requests, analyses, and analyzers now inherit their dimension-specific rank
owners and expose `band_subspace_rank`. The maintained Periodic-1D rank-two triad and the
rank-one applicability action/result inherit their corresponding rank capabilities
directly. The Periodic-1D rank-$N$ analysis request inherits
`Periodic1DRankNGaugeAlignmentCapability`; the longer name remains necessary because
`Periodic1DRankNGaugeAlignment` already owns the alignment-route vocabulary. Rank-one
remains the operator-trivial $U(1)$ boundary and does not acquire fabricated numerical
alignment channels.

### Gauge transformation

`ksdft2effmass.gauge_transformation.SampledFiniteRankGaugeTransformation` holds an
already selected unitary at each ordered sample. It applies $F\mapsto FU$ to frames
and $H\mapsto U^\dagger H U$ to represented operators. The same namespace constructs
sampled transformations from finite-rank Givens circuits. Periodic 1D Fourier angle
fields and periodic 2D/3D rank-N synthetic transformations consume those mechanics.
They do not solve for an alignment or propagate a frame along a route.

`ksdft2effmass.solidstate.GaugeTransformation` takes a `GaugeRotation` and evaluates
it at caller-supplied coordinates. It applies the same operator conjugation but admits
rotations with a caller-supplied absolute unitarity tolerance. The sampled type stores
validated matrices and uses its own fixed tolerance. Rank-two 1D locality and support
truncation analyses still use the coordinate-evaluated action. The two surfaces
share the conjugation, not the input or validation contract. Any consolidation should
first compare those contracts and the consumers' expectations.

### Frame transport

`ksdft2effmass.frame_transport.base.FrameTransport` identifies analysis of represented
frames propagated along an explicit ordered route. It remains distinct from pointwise
gauge alignment: alignment determines or assesses an action between frames, whereas
transport composes link actions and may assess closure, sewing, or plaquette evidence.
Membership does not imply band equivalence, hopping locality, support truncation, or a
unique global gauge. PhysKit remains the owner of reusable physical frame-transport
primitives; KSD owns only its study-specific requests, analyses, typed outcomes, and
evidence policy. The concrete `solidstate.PolarBandFrameTransporter1D` is still used
by the 1D rank-two transport analysis; the 1D rank-N analysis instead wraps
PhysKit's `ClosedLoopPolarFrameTransporter`. `solidstate.BandFrameAligner1D` fits two
existing paths pointwise and does not propagate one path sequentially.

The analysis roles follow the full domain-to-periodic-to-dimension-to-rank chain:
`FrameTransportAnalysisRequest`, `FrameTransportAnalysis`, and
`FrameTransportAnalyzer` specialize through their `PeriodicFrameTransport...` roles,
then through `Periodic1D`, `Periodic2D`, or `Periodic3D`, and finally through sibling
rank-two and rank-$N$ owners. Concrete requests, analyses, and zero-argument analyzers
inherit those roles without adding serialization to the capability hierarchy. Historical
`retained_rank` fields remain where they are part of an established study or provenance
record; the capability accessor is `band_subspace_rank`.

The implemented Periodic1D/2D/3D rank-two leaves and Periodic1D/2D/3D rank-$N$ leaves
adopt this hierarchy. Rank four remains a rank-$N$ value rather than a namespace. No
Periodic2D or Periodic3D rank-one transport role is introduced because no corresponding
scientific implementation exists. Rank-$N$ resolved and failed Periodic1D subanalyses
inherit analysis roles without falsely claiming that they retain the top-level aggregate
request.

### Subspace reduction

`ksdft2effmass.subspace_reduction.SubspaceReduction` identifies an explicit map from a
parent state space to a retained state space.

The domain distinguishes:

1. spectral-subspace selection or truncation as the modeling decision;
2. projection onto the retained subspace;
3. orthogonal compression as the finite construction of
   $P H P|_{\operatorname{Ran}P}$; and
4. any later basis transformation inside the retained space.

An external spectral gap qualifies a selected subspace. It is not a reduction error.
Existing Hamiltonian and subspace owners remain authoritative; this package must not
copy their matrix construction or state-space definitions.

Current nominal assignment:

- `ksdft2effmass.hamiltonian.reduction.SpectralReduction`.

The audited periodic families consume already represented retained-space operators; they
do not themselves perform spectral-subspace selection or orthogonal compression. They
therefore do not gain `SubspaceReduction` merely because their models have rank two or
rank $N$.

### Representation equivalence

`ksdft2effmass.representation_equivalence.RepresentationEquivalence` identifies a
comparison of representations after their state spaces, basis conventions, gauge
actions, energy references, units, and sampling geometry have been aligned.

Isospectrality alone does not establish representation equivalence. PhysKit continues
to own physical frame transport, and Project Koios Optimization continues to own
unit-free alignment algorithms. KSD owns the admitted equivalence semantics, result
fields, thresholds, and evidence policy.

Current nominal assignments:

- `Periodic1DRank2PointAnalysis`, which compares the untruncated
  reference and gauge-rotated representations at one amplitude; and
- `Periodic1DRankNRecoveryAnalysis`, which keeps frame recovery and represented-
  operator recovery distinct for one explicitly selected gauge alignment; and
- `BandEquivalenceHoppingLocalityRepresentationEquivalenceAnalysis`, which retains the
  family-specific state-space identity, direct-band, covariance, restricted-rotation,
  correlation, and operator-threshold diagnostics for the rank-two 2D/3D family.

The broader 2D/3D point aggregate remains unassigned because it combines qualification,
representation, support-truncation, and numerical-consistency channels. It now composes
the typed representation-equivalence result while projecting the historical scalar
attributes used by the unchanged retained record. This decomposition does not label the
mixed point aggregate as one universal analysis result.

### Band-equivalence and hopping-locality aggregate

`BandEquivalenceHoppingLocality` is a thin coordinator founded on band equivalence. It
has domain, periodic, dimensional, and sibling rank-two/rank-$N$ ownership roles for
aggregate requests, analyses, analyzers, supporting actions, and truthful standalone
values. Aggregate membership does not make an object a reusable gauge-alignment,
frame-transport, hopping-locality, or support-truncation owner; those operations retain
their dedicated hierarchies and are composed through direct immutable instances.

Periodic2D/3D rank-$N$ family objects and case expanders expose plural
`band_subspace_ranks`. Their concrete case analyses, case analyzers, independent
references, and case-verification actions expose singular `band_subspace_rank`. The
Periodic1D rank-$N$ aggregate is already one bound rank/depth calculation and therefore
also exposes singular `band_subspace_rank`. This prevents a single case from claiming a
complete family inventory. Rank-two and rank-$N$ remain siblings, and rank four remains
a rank-$N$ value rather than a namespace.

Wire-owner records remain serialization objects. Existing recorders, verifiers, and
authenticated visualization projections receive aggregate action or value ownership
only where the applicable rank can be reported without changing retained bytes.
In-memory case expansion, analysis, independent-reference, verification, recording, and
visualization composition consumes immutable instances directly. Serialization round
trips remain limited to explicit byte authentication and retained-record admission; they
are not a mechanism for ordinary analysis composition.

### Hopping locality

`ksdft2effmass.hopping_locality.HoppingLocality` identifies diagnostics on an
unchanged hopping-coefficient representation. It requires concrete owners to declare
the coefficient index space, support geometry, basis, gauge, normalization, and
range inventory. It does not imply coefficient removal or construction of a
finite-support operator.

`PeriodicHoppingLocality` inserts the explicit periodic-boundary layer before the
`Periodic1D`, `Periodic2D`, and `Periodic3D` dimensional roles. Requests, analyses,
and analyzers follow the same domain-to-periodic-to-dimension-to-rank chain used by the
other extracted operations. Rank-one Periodic1D, rank-two Periodic1D/2D/3D, and rank-$N$
Periodic1D/2D/3D leaves expose `band_subspace_rank`; rank-two and rank-$N$ remain
siblings. Historical `retained_rank` or `rank` fields remain on established study
values where they carry existing scientific or provenance meaning.

Standalone values such as `Periodic1DRank2HoppingPower`, rank-one and rank-two tail
results, and `Periodic1DRankNHoppingTailResult` inherit rank-specific locality value
owners. They diagnose unchanged coefficients and do not become support-truncation
results. The rank-two point analysis remains a mixed representation-equivalence and
locality owner and is not relabeled as a standalone hopping-locality analysis.

Locality resolution is an additional peer distinction within this nominal family.
Cell-block locality measures \(\lVert T(\mathbf n)\rVert_F^2\); orbital-resolved
locality measures \(\lvert T_{\alpha\beta}(\mathbf n)\rvert^2\) using an explicit
ordered basis embedding; and MLWF-resolved locality adds correlated Wannier identities,
centers, and localization/gauge provenance. The model does not infer or select one of
these resolutions. The prospective contracts are documented under
[`ksdft2effmass.hopping_locality`](hopping_locality/index.md).

### Real-space support truncation

`ksdft2effmass.support_truncation.SupportTruncation` identifies irreversible removal
from an explicitly declared representation support without selecting a physical
domain. `ksdft2effmass.real_space_support_truncation.RealSpaceSupportTruncation`
specializes that root to represented real-space operator support after the basis and
gauge have been fixed.

The domain request, analysis, and analyzer roles specialize through periodic real
space and then through `Periodic1DSupportTruncation`,
`Periodic2DSupportTruncation`, or `Periodic3DSupportTruncation`. Implemented leaves
continue through rank-specific owners: Periodic1D rank one, rank two, and rank $N$;
and Periodic2D/3D rank two and rank $N$. Requests, analyses, analyzers, and truthful
standalone values expose `band_subspace_rank`. Rank-two and rank-$N$ owners are
siblings, and a represented rank of four remains a rank-$N$ value rather than a
`rank4` namespace. Historical `retained_rank` fields remain only where they preserve
an established model-reduction or provenance contract.

The mirrored concrete names use `Periodic1DRank2SupportTruncation...` and
`Periodic1DRankNSupportTruncation...` for their request, analyzer, and analysis
surfaces. Historical shorter rank-two request, analyzer, and analysis names remain
identical class aliases.

Admitted geometry-specific policies are:

- symmetric integer ranges in 1D;
- complete metric shells in 2D and 3D; and
- explicit conjugate-closed support groups for anisotropic studies.

PhysKit owns reusable lattice geometry and `LatticeDisplacement`. KSD owns the
immutable admission policies `SymmetricRangeSupport1D`,
`MetricShellSupportInventory`, and `ConjugateClosedSupport`, including which complete
support sets are admitted, which cutoffs are evaluated or selected, and how unresolved
threshold outcomes are retained. The `real_space_support_truncation` domain admits
2D/3D geometry nominally through `MetricGeometry` and basis-resolved geometry through
`BasisResolvedMetricGeometry`. `BandEquivalenceHoppingLocalityCase` inherits the latter and
keeps its family-specific serialization. `MetricShellValueAnalyzer` calculates scaled
integer metric values and an explicit rounding defect for any finite periodic
inventory, including a cyclic inventory with unpaired Nyquist representatives.
`MetricShellSupportClassifier` adds the stronger sorted, unique, zero-containing, and
conjugate-closed admission needed to construct `MetricShellSupportInventory` and its
explicitly named `ordinal_shell_indices`. Existing dimensional cutoffs continue to use
the preserved metric values, which need not be contiguous. Historical retained fields
named `shell_index` or `shell_indices` remain unchanged; derived `metric_shell_value`
and `metric_shell_values` properties make their semantics explicit without changing
canonical bytes.

`RealSpaceSupportTruncationToleranceSelector` is the shared 1D/2D/3D cutoff-selection
action. `RankNormalizedMatrixFrobeniusErrors` owns its maximum and root-mean-square
errors; `OrderedEigenvalueErrors` owns its maximum-absolute and root-mean-square errors.
`RealSpaceSupportTruncationErrors` composes those exact immutable values rather than
exposing four unrelated scalar fields. Each immutable
`RealSpaceSupportTruncationComparison` binds one exact support to its reference- and
comparison-route errors. `RealSpaceSupportTruncationToleranceSelectionRequest` owns and
validates the ordered, strictly nested comparison inventory and exposes its typed error
channels. `RealSpaceSupportTruncationToleranceSelection` accepts only that request and
derives all four outcomes, so callers cannot independently supply inconsistent source
and result state. The selector remains the action-facing facade and delegates to this
canonical construction. Selection evaluates the matrix-Frobenius maximum and
ordered-eigenvalue maximum-absolute channels separately for the reference and comparison
models.
When the admitted support sequence is $S_0 \subset S_1 \subset \cdots$, the selected
index is

$$
j_* = \min\{j : E(S_j) \leq \tau\}.
$$

The typed outcome is `MinimumToleranceSatisfyingSupport`; absence of such an index is
`SupportToleranceUnresolved`. The selector does not assume that the sampled errors are
monotone. Family adapters project the exact support back to a symmetric-range or metric-
shell label. Historical retained names such as `first_passing_range` and
`reference_band_shell` remain compatibility fields, not the terminology of the shared
scientific API.

`RealSpaceSupportTruncationFamilyRequest` owns an ordered, unique family-coordinate
inventory. `RealSpaceSupportTruncationFamilyMember` binds one coordinate to one outcome
that nominally inherits `RealSpaceSupportTruncation`, and
`RealSpaceSupportTruncationFamily` enforces complete order-preserving coverage. These
generic values are dimension- and rank-independent and contain no parent-model,
state-space, alignment, sampling, unit, threshold, or retained-wire policy. The
`Periodic1DRank2TruncationFamilyAnalysis` adapter composes the existing rank-two
truncation analyzer at every declared parent scale and derives each point's four support
decisions from the canonical tolerance-selection request. Its independent verifier
reconstructs every member once, delegates member comparison to the focused truncation
verification assessor, and derives expected decision identities through
`Periodic1DRank2TruncationToleranceSelectionIndependentReferenceAnalyzer` without
calling either production selector. This adapter-specific verification does not assign
a generic scientific tolerance or authenticity claim to the family base.

These nominal analysis contracts and derived classifications do not become retained
evidence identities. Hamiltonian and band errors after a cutoff are consequences of
real-space support truncation; they are not spectral-subspace truncation errors.

Current nominal assignments:

- the dimension- and rank-independent `RealSpaceSupportTruncationFamily`;
- `Periodic1DRank2SupportTruncationAnalysis`,
  `Periodic1DRank2TruncationRange`, the support adapter
  `Periodic1DRank2TruncationToleranceSelector`, and the parent-family
  adapter `Periodic1DRank2TruncationFamilyAnalysis`;
- `Periodic1DRankNSupportResult` and the request-bound
  `Periodic1DRankNSupportTruncationAnalysis`; and
- `BandEquivalenceHoppingLocalityShellAnalysis` for complete metric shells in the maintained
  2D/3D owner; and
- `RealSpaceSupportTruncationToleranceSelector` and its immutable support-selection
  values, shared by 1D, 2D, and 3D family adapters.

### Numerical consistency

`ksdft2effmass.numerical_consistency.NumericalConsistency` identifies agreement or
stability under one explicitly named finite numerical variation or independent route.

Interpolation, Fourier reconstruction, Parseval balance, mesh refinement, eigensolver
residuals, and independent-route defects remain separate channels. This domain does not
supply a universal score or tolerance and does not convert software agreement into
scientific validation.

`ReciprocalMeshShape` is a rank-independent one-, two-, or three-dimensional axis-size
value. `NestedReciprocalMeshInventory` admits only a common dimension and exact
axiswise integer nesting, with at least one axis strictly refined at every step; it does
not require isotropic refinement. `ReciprocalMeshRefinementFamilyRequest` binds that
mesh inventory to an ordered, unique family-coordinate inventory.
`ReciprocalMeshRefinementFamilyMember` binds one coordinate to one outcome that
nominally inherits `NumericalConsistency`, and `ReciprocalMeshRefinementFamily` enforces
complete order-preserving coverage. These generic values contain no parent-model,
state-space, alignment, threshold, rank, or retained-wire policy. Dimension- and
rank-specific adapters continue to own those semantics and their closed outcome
variants.

Independent family verification remains in memory. Each adapter invokes its existing
independent verifier for every closed member outcome, and
`MemberwiseCompositeVerificationComposer` only supplies stable index prefixes and
composition of the already-produced observations. It performs no scientific
reconstruction and defines no universal comparison tolerance.

Current nominal assignments:

- `PeriodicTensorGridSeparationAnalyzer`, which measures reduced-coordinate torus
  separation without folding that sampling diagnostic into a model error;
- `BandEquivalenceHoppingLocalityMetricCovarianceDefectResult`, which retains the
  family-selected 2D or 3D primitive-basis probe identity separately from its maximum
  binary64 squared-length defect; the probe remains campaign-specific rather than a
  universal geometry invariant;
- `ScalarRefinementDiagnostics`;
- the dimension- and rank-independent `ReciprocalMeshRefinementFamily`;
- `Periodic1DRank2MomentumRefinementAnalysis`, its
  `Periodic1DRank2MomentumRefinementFamilyAnalysis` adapter, and
  `Periodic1DRank2AdaptiveAmplitudeAnalysis`;
- `Periodic1DRankNFourierAnalysis`,
  `Periodic1DRankNInterpolationAnalysis`, and
  `Periodic1DRankNRefinementAnalysis`; and
- `BandEquivalenceHoppingLocalityRefinementPair`,
  `BandEquivalenceHoppingLocalityRefinementAssessment`,
  `BandEquivalenceHoppingLocalityAmplitudeMidpointAnalysis`, and
  `BandEquivalenceHoppingLocalityFlatAmplitudeResolutionAnalysis`.

The momentum and amplitude outcome unions remain closed, family-specific variants.
Their exact-type admission and existing convergence or exhaustion semantics are
unchanged. Plain 2D/3D refinement and amplitude results gain only nominal ownership;
their retained record projections and canonical mappings remain family-owned.

## Cross-family ownership audit

The current rank-two 1D, rank-$N$ 1D, and rank-two 2D/3D owners crosswalk as follows.
A dash means that the family does not perform a cohesive operation in that domain, not
that evidence has been silently omitted.

| Family | Subspace reduction | Representation equivalence | Hopping locality | Real-space support truncation | Numerical consistency |
|---|---|---|---|---|---|
| rank-two 1D embedded subspace | shared `SpectralReduction` owner upstream; no family-local duplicate | untruncated point analysis | hopping-power values on unchanged coefficients | symmetric-range truncation range and aggregate, with parent-family truncation adapted to the generic truncation family | momentum and adaptive-amplitude refinement, with parent-family momentum refinement adapted to the generic reciprocal-mesh family |
| rank-$N$ 1D alignment | —; retained rank is a model input, not proof of a reduction operation | request-bound frame and represented-operator recovery | symmetric-range coefficient tails and monotonicity on the unchanged Fourier series | symmetric-range support result and locality compatibility aggregate | Fourier reconstruction/Parseval/Hermiticity, shifted interpolation, and mesh refinement |
| rank-two 2D/3D locality | —; the campaign starts from a finite represented parent | typed direct-band, covariance, restricted-alignment, correlation, and threshold result composed by the mixed point aggregate | family-owned shell-power diagnostics | complete metric-shell analysis | covariance-route defect, amplitude resolution, midpoint validation, and adjacent-mesh refinement |

The audit found no competing implementation of Hamiltonian compression, PhysKit
lattice geometry or frame transport, or Project Koios Optimization alignment
algorithms in the nominal-root packages. Dependencies point from family owners toward
the interface-free KSD roots, PhysKit physical primitives, and Optimization numerical
algorithms. None of the six generic roots imports a calculation family.

The family aggregates `Periodic1DRank2Analysis`,
`Periodic1DRankNBandEquivalenceHoppingLocalityAnalysis`,
`BandEquivalenceHoppingLocalityPointAnalysis`, `BandEquivalenceHoppingLocalityCaseAnalysis`, and
`BandEquivalenceHoppingLocalityAnalysis` intentionally remain outside these roots because
they combine several scientific operations or evidence channels. Assigning one of
these aggregates to a single root would erase distinctions rather than clarify
ownership.

The former 2D/3D representation-equivalence gap is resolved by an immutable plain
scientific result composed inside `BandEquivalenceHoppingLocalityPointAnalysis`. The retained
`PointDiagnostic` continues to project its historical scalar fields, so no field named
`representation_equivalence` enters canonical bytes. No universal cross-family
analysis aggregate is recommended.

## Dependency direction

The intended dependency direction is:

1. Project Koios Optimization supplies unit-free numerical algorithms;
2. PhysKit supplies reusable physical geometry, frame transport, and lattice
   primitives;
3. KSD domain packages supply scientific interpretation, admission, thresholds, and
   immutable results; and
4. calculation-family packages compose these domains into requests, aggregate records,
   verification, and evidence identities.

The six generic nominal roots have no dependency on periodic calculation families,
serialization, plotting, or workflow code.

## Retained-byte and migration rule

Nominal inheritance does not alter dataclass fields, `_mapping()` output, `to_dict()`,
canonical `to_json()`, or any closed wire variant. Existing retained serializers remain
the byte owners. The generic reciprocal-mesh and real-space-support-truncation families
and their rank-two 1D adapters are in-memory scientific values and create no retained
schema or canonical bytes. A future field or schema change requires an explicitly
versioned record rather than reinterpretation of historical bytes.

Migration proceeds by extracting one scientifically cohesive owner at a time. A class
that combines multiple domains is not assigned to whichever root is most convenient;
it is split or projected into immutable domain results while its family aggregate and
evidence identity remain intact.

## Evidence boundary

The nominal-root tests establish importability and inheritance without structural
admission. Focused geometry tests establish the declared 1D direct/reciprocal types and
finite $q \leftrightarrow k$ conversion. Focused family tests also establish that the
new derived geometry and support projections leave selected canonical typed bytes
unchanged. These software checks do not establish complete historical scalar parity,
numerical convergence, scientific correctness, or authentication of retained
calculations. Those checks remain required for each subsequent family migration.
