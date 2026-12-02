# Current-library capability crosswalk and monograph rewrite plan

## Status and scope

This document starts the rewrite of the living research monograph against the
maintained `ksdft2effmass` library. It records the library capabilities that may support
new controlled calculations, the manuscript locations affected by those capabilities,
and the gaps that must be closed before stronger claims are written.

The inspected repository state is commit
`1c9a2f7719b64758a1e7ede4b867acb420a2b6ab`. The calculation artifacts used by a
manuscript revision remain identified by their retained SHA-256 manifests. Later
commits may revise this crosswalk, the calculations, and the manuscript in place.

This is a software-to-evidence planning record. It is not a calculated result,
scientific validation, uncertainty quantification, or authorization to run Quantum
ESPRESSO or Wannier90.

## Architecture documentation and authority

This plan consumes, rather than replaces, the Architecture v2 records. Architecture
documentation owns package responsibilities, dependency direction, migration targets,
and implementation gates; public source and its tests determine what is implemented at
the inspected commit; retained calculations and manifests determine what was actually
calculated.

| Architecture record | Role in this crosswalk |
|---|---|
| [`periodic/index.md`](../../architecture/v2/ksdft2effmass/periodic/index.md) | Governs the separation of scientific models, retained spaces and operators, represented operators, effective models, and executable campaigns. |
| [`periodic/retained-spaces-and-operators.md`](../../architecture/v2/ksdft2effmass/periodic/retained-spaces-and-operators.md) | Prevents retained evidence from being mistaken for a scientifically retained subspace or operator. |
| [`periodic/reduction-and-evidence-boundaries.md`](../../architecture/v2/ksdft2effmass/periodic/reduction-and-evidence-boundaries.md) | Governs alignment, truncation, fitting, route comparison, withheld evidence, negative outcomes, and error separation. |
| [`periodic/campaign-execution.md`](../../architecture/v2/ksdft2effmass/periodic/campaign-execution.md) | Requires immutable campaign state to remain separate from executable Actions and Workflows. |
| [`periodic/current-to-target-class-crosswalk.md`](../../architecture/v2/ksdft2effmass/periodic/current-to-target-class-crosswalk.md) | Identifies implemented foundations and unresolved source migrations; proposed target names are not treated as public APIs. |
| [`periodic-1d-capability-extraction-inventory.md`](../../architecture/v2/ksdft2effmass/periodic-1d-capability-extraction-inventory.md) | Defines the extracted Appendix G lower layers, campaign-owned controls, and outstanding calculation producers. |
| [`periodic2d-capability-parity.md`](../../architecture/v2/ksdft2effmass/periodic2d-capability-parity.md) | Defines the Appendix H parent-capability gate and blocks further defect work until applicable parity requirements are met. |
| [`research-monograph-software-extraction-audit.md`](../../architecture/v2/ksdft2effmass/research-monograph-software-extraction-audit.md) | Supplies the integrated, partially extracted, not extracted, and not-applicable classifications for calculations and manuscript appendices. |
| [`operators/index.md`](../../architecture/v2/ksdft2effmass/operators/index.md) and [`solid-state/index.md`](../../architecture/v2/ksdft2effmass/solid-state/index.md) | Bound fixed-representation operator mechanics and reusable finite-lattice/reciprocal composition respectively. |
| [`periodic-native-evidence-presence-audit.md`](../../architecture/v2/ksdft2effmass/periodic-native-evidence-presence-audit.md) | Records read-only native-artifact authentication without promoting it to a new calculation or material validation. |

Architecture pages can describe an accepted target that is not yet implemented. For
that reason, this plan uses the following status values:

- **maintained** — implemented through a supported public owner at the inspected commit;
- **partially extracted** — reusable public lower layers exist, but one or more
  scientific owners, producers, orchestration steps, or verifiers remain local;
- **historical-only** — retained evidence exists, but the producing route is not the
  supported route for a new calculation;
- **unmerged** — capability appears only outside the inspected commit and is excluded
  from this plan until integrated; and
- **unsupported/planned** — neither a maintained public route nor adequate retained
  evidence presently supports the claim.

When architecture and source status differ, the stricter boundary governs. An accepted
target does not make a class implemented, and an existing class does not satisfy the
target merely because it has a plausible name.

## Rewrite principles

1. The monograph is the long-form living account. It is rewritten when current library
   capabilities and new evidence change the supported narrative.
2. New controlled calculations use maintained public DataObjects and Actions that obey
   the applicable architecture boundary. Frozen historical scripts may remain
   provenance sources, but they are not the preferred implementation for new evidence.
3. A public API and passing software tests establish software behavior only. Numerical
   claims require retained calculation evidence and independent reconstruction;
   material claims require separate scientific validation.
4. Operators are compared only after their state spaces, bases, coordinates, units,
   geometry, gauge, spin convention, and energy reference are made compatible.
5. Projection, basis alignment, finite Fourier transformation, truncation, fitting, and
   model selection remain distinct operations.
6. Training, guard, and withheld samples retain separate roles. Withheld observations
   may diagnose generalization but may not update a fit, threshold, witness, or
   certificate.
7. A feasible witness supports compatibility within its frozen contract. Failed search
   does not establish incompatibility; a positive separation claim requires a certified
   lower bound over the declared domain.

## Capability crosswalk

| Capability | Maintained owner | Current evidence/readiness | Monograph destination | Required next work |
|---|---|---|---|---|
| Represented state-space, basis, geometry, energy-reference, and operator records | `ksdft2effmass.operators` (`StateSpace`, `Basis`, `Geometry`, `EnergyReference`, `OperatorRecord`) | Public typed foundation with compatibility, difference, residual, serialization, and compression Actions | `chapters/operator-comparison.tex`, `chapters/evidence-for-model-adequacy.tex`, and `chapters/current-evidence-boundary.tex`; Appendices C, G, H, and I | Rewrite operator-comparison prose around explicit records; new calculations must not subtract unidentified arrays |
| Compatibility-first operator subtraction and residual analysis | `OperatorRecordCompatibilityAnalyzer`, `OperatorRecordDifferencer`, `OperatorRecordResidualAnalyzer`, `OperatorRecordComparator` | Ready for new finite represented-operator calculations; no alignment or unit inference is performed implicitly | `chapters/operator-comparison.tex` and `chapters/current-evidence-boundary.tex` | Add a controlled adverse case showing fail-closed metadata incompatibility separately from numerical residuals |
| Orthogonal spectral retention and compression | `OrthogonalSpectralSubspaceSelector`, `OperatorCompression` | **Partially extracted:** numerical selection and compression are maintained, but the architecture crosswalk records no complete manuscript-level parent-qualified retained-subspace and exact-retained-operator owner | `chapters/operator-comparison.tex`, `chapters/bulk-representations.tex`, and `chapters/bulk-reduced-models.tex`; Appendix C | Introduce or complete the scientific retained-space/operator owners before a new campaign claims that identity; do not treat `OperatorCompressionResult` alone as the retained operator |
| Nominal periodic scientific-model hierarchy and toy-model catalog | `ksdft2effmass.periodic` | **Maintained foundation:** public one-, two-, and three-dimensional model roles and explicit toy-model catalog; adoption of several historical toy records into that hierarchy remains incomplete | `chapters/model-adequacy.tex`, `chapters/bulk-representations.tex`, and `chapters/current-evidence-boundary.tex`; Appendices G and H | Replace prose that treats calculation scripts as model owners, but do not imply that every current toy record already satisfies nominal model ownership |
| One-dimensional reciprocal meshes, finite plane-wave sewing, transported frames, projectors, and pointwise unitary alignment | `ksdft2effmass.solidstate` (`CenteredUniformReciprocalMesh1D`, `PlaneWaveReciprocalSewingConstructor`, `PolarBandFrameTransporter1D`, `BandProjectorPathConstructor1D`, `BandFrameAligner1D`) and `ksdft2effmass.sewing` (ambient reciprocal-endpoint values and six reserved sewing categories) | Reusable public Actions are ready for their bounded contracts; the implemented finite-cutoff plane-wave shift must not be confused with ambient endpoint sewing or the six still-abstract categories, and pointwise unitary Procrustes must not be confused with a constrained physical alignment family | `chapters/sewing-maps-and-periodic-fibers.tex`, `chapters/composite-band-gauge-alignment.tex`, and `chapters/operator-comparison.tex`; Appendix G | Retain finite-index completeness and unitarity diagnostics; use the foundational derivation to keep reciprocal sewing, pointwise gauge recovery, and constrained physical alignment separate |
| Metric-aware finite-group symmetry mathematics | Proposed incubation at `ksdft2effmass.symmetry`; intended later destination `projectkoios.physkit.solidstate.symmetry` | **Design only:** four architecture pages under `docs/architecture/v3/ksdft2effmass/symmetry/`; no package, approved executable API, native electronic-action extractor or silicon sector result. Existing abstract `SymmetrySewing` remains distinct | `chapters/symmetry-actions-and-represented-subspaces.tex`, `chapters/sewing-maps-and-periodic-fibers.tex`, and Appendix M | Reuse PhysKit lattice primitives; qualify ordinary complex-linear metric actions and synthetic controls first. Simulations owns native QE/Wannier extraction; reusable mathematics belongs to the incubation/PhysKit layer; KSD owns campaign source admission, uncertainty, thresholds and dispositions. Migration requires separate review |
| Wilson-loop spectra and phase-set comparison | `WilsonLoopSpectrumCanonicalizer1D`, `WilsonLoopPhaseSetComparator1D` | Public bounded one-dimensional loop diagnostics; these utilities do not construct basis embeddings, reciprocal loops, selected subspaces, or general sewing maps | `chapters/sewing-maps-and-periodic-fibers.tex`, `chapters/operator-comparison.tex`, and `chapters/evidence-for-model-adequacy.tex`; Appendix G | Use in a new composite calculation only with explicit basis, loop, selected-subspace, sewing, and gauge controls |
| Projected reciprocal operators | `BandProjectedOperatorPathConstructor1D`, `ReciprocalOperatorSamples1D` | Public and ready when parent operators and compatible frames are supplied | `chapters/composite-band-gauge-alignment.tex`, `chapters/operator-comparison.tex`, and `chapters/bulk-reduced-models.tex`; Appendix G | Retain the parent/frame correlation in each result rather than storing only derived hopping blocks |
| Complete matrix-valued reciprocal-to-hopping transform and inverse interpolation | `ReciprocalOperatorFourierTransformer1D`, `BlockHoppingInterpolator1D`, `BlockHoppingModel1D` | Public and ready for scalar or multiband operators on complete uniform meshes | `chapters/composite-band-gauge-alignment.tex`, `chapters/operator-comparison.tex`, and `chapters/bulk-reduced-models.tex`; Appendix G | New results must state the reciprocal mesh, representative convention, units, and reconstruction tolerance |
| Symmetric hopping truncation and omitted-block norm | `BlockHoppingTruncator1D`, `BlockHoppingTruncationResult1D` | Public and ready; omitted-block norm is a representation diagnostic, not a physical energy fraction | `chapters/evidence-for-model-adequacy.tex` and `chapters/bulk-reduced-models.tex`; Appendix G | Add block-resolved and withheld spectral diagnostics for every tested range |
| Weighted direct hopping fit and route comparison | `BlockHoppingLeastSquaresFitter1D`, `BlockHoppingModelComparator1D` | Public and ready; rank and conditioning are retained, and fit weights are explicit | `chapters/evidence-for-model-adequacy.tex`, `chapters/bulk-reduced-models.tex`, and `chapters/current-evidence-boundary.tex`; Appendix G | Recalculate matched and changed-objective routes through the maintained Actions |
| Hopping Hermiticity, Parseval, and scalar band-shape diagnostics | `BlockHoppingHermiticityAnalyzer1D`, `HoppingParsevalAnalyzer1D`, `ScalarHoppingBandShapeAnalyzer1D` | Public and ready; global diagnostics do not replace individual block inspection | `chapters/evidence-for-model-adequacy.tex` and `chapters/current-evidence-boundary.tex`; Appendix G | Add an explicit diagnostic ledger to the new calculation result |
| End-to-end one-dimensional single-band Fourier reduction | direct typed `ksdft2effmass.model_systems.mathieu1d` lifecycle consuming canonical numerical owners | **Retained unsealed direct execution:** exact typed configuration/result bytes, byte-owning independent verification, positive weights, explicit roles, sampled gaps, rank/conditioning, authenticated figures, and a buildable report; predecessor artifacts are absent from the live tree | Appendix G; `chapters/current-evidence-boundary.tex`; `experiment-references.json` | Keep the bounded synthetic interpretation; sampled gaps are not continuum isolation, and no predecessor dataset is a live input |
| Constrained one-dimensional spectral/operator admissible sets | `Periodic1DConstrainedAdmissibleSetCalculator`, its typed results, schema-v1 serializer, and verifier | **Complete bounded synthetic M3 package:** composes the rank-two M2 baseline with a two-parameter candidate domain, a finite global-rotation family, normalized spectral and operator losses, common-witness and analytic separation routes, disjoint withheld diagnostics, and hopping-locality diagnostics; the corrected public and standalone verification routes pass adversarial role, domain, manifest-correlation, and certificate-premise checks | `chapters/admissible-sets-and-certificates.tex`, `chapters/evidence-for-model-adequacy.tex`, and Appendix G | Preserve the finite-family, synthetic, threshold-relative, and post-hoc sensitivity boundaries in every extracted claim |
| One-dimensional isolated, stress, and composite retained-result correlation and verification | `Periodic1DIsolatedVerifiedWorkflow`, `Periodic1DStressVerifiedWorkflow`, `Periodic1DCompositeVerifiedWorkflow` | **Partially extracted:** maintained read-only verification of reconstructable historical channels; composite and gauge/localization calculation producers remain outstanding | Appendix G; `chapters/current-evidence-boundary.tex` | Preserve as historical verification and implement a new composite producer before claiming a current-library end-to-end composite campaign |
| Wannier90 interface preparation and native artifact verification | Public integration and periodic-1D native-artifact Workflows | Execution-free preparation, parsing, authentication, and verification are available; they do not authorize or execute Wannier90 | `chapters/evidence-for-model-adequacy.tex` and `chapters/bulk-representations.tex`; Appendix G | Rewrite the interface boundary; do not schedule a new external execution without separate authorization |
| Two-dimensional cosine-model plane-wave and finite-difference represented parents | `ksdft2effmass.periodic.periodic2d.models.control_models` | **Partially extracted:** typed requests, constructors, represented results, and cosine parameters have canonical model-family source ownership; nominal `Periodic2DModel` adoption and the broader parity gate remain open | Appendix H; `chapters/operator-comparison.tex` and `chapters/evidence-for-model-adequacy.tex` | Use the maintained representation constructors in a new convergence/common-space calculation while preserving the bounded synthetic interpretation |
| Two-dimensional common-space operator comparison | `Periodic2DCommonSpaceOperatorComparator` | **Maintained bounded Action:** transports the finite-difference operator into plane-wave space and reports threshold-free operator defects; it does not decide scientific acceptance | `chapters/operator-comparison.tex`; Appendix H | Ready for a new library-native calculation with prospectively declared grids and interpretation rules |
| Two-dimensional retained scalar, composite, topology, optimizer, and Wannier90 campaign records | `ksdft2effmass.periodic2d` campaign DataObjects and verifiers | **Partially extracted/historical-only producers:** historical results can be decoded and independently reconstructed where retained data permit; granular scientific result owners, stress coverage, several result-producing Actions, and native authentication paths remain incomplete or calculation-local | `chapters/evidence-for-model-adequacy.tex` and `chapters/current-evidence-boundary.tex`; Appendix H | Complete the applicable parity-gate owners and public producers before using these channels for a new end-to-end library-native campaign |
| Two-dimensional finite-defect representation, extraction, locality, Folding and Null-Alignment Controls, and exact synthetic parent qualification | `Periodic2DDefectRepresenter`, `Periodic2DDefectPerturbationExtractor`, `Periodic2DDefectLocalityAnalyzer`, plus folding/null and parent-qualification contracts in `ksdft2effmass.campaigns.research_monograph.impurity_defect_2d` | **Partially extracted:** public finite represented-operator capabilities, the authored folding/null lifecycle, and a retained three-parent qualification over fourteen shapes and the full 9x9 twist mesh are maintained at `calculations/periodic2d_rank_defect/`; independent parent verification uses separate FFT and sparse seam/uniform arithmetic | `chapters/impurity-operator-extraction.tex` and `chapters/current-evidence-boundary.tex`; Appendix J | Use the qualification only for the exact dimensionless synthetic parents and frozen perturbation terms; historical authority/stops, Onsite Extraction and Covariance Controls, Defect-Model Discrimination, isolation thresholds, and Finite-Domain Sensitivity execution remain separate |

## Architecture-driven gaps that constrain the rewrite

| Gap | Architectural consequence | Rewrite consequence |
|---|---|---|
| No complete parent-qualified scientific retained-subspace and exact-retained-operator owner is recorded by the active class crosswalk | Numerical frames, compression results, reciprocal samples, and encoded documents cannot individually stand in for the scientific retained object | `chapters/operator-comparison.tex`, `chapters/bulk-representations.tex`, and `chapters/bulk-reduced-models.tex` and Appendices G/H must describe these as supporting representations until the missing owner is implemented |
| The canonical `periodic1d` migration remains incomplete | Current `campaigns.periodic_1d` public APIs are maintained migration input, not proof that the target namespace and object split are complete | Cite exact current imports in calculation provenance and describe the target architecture separately |
| The periodic2d parity gate remains open | Existing campaigns do not substitute for missing stress, typed scientific-result, alignment, hopping-route, and native-authentication owners | M4 may test maintained represented-parent/common-space mechanics; M5/M6 remain blocked on targeted extraction |
| Correlation and verification are more complete than fresh composite production | Successful replay does not demonstrate a current producer route | Preserve retained Appendix G/H findings, but label new end-to-end production claims as planned until public producers exist |
| Native Wannier90 bytes were authenticated read-only | Presence, parsing, and identity checks are not a new localization calculation or scientific validation | Keep native evidence in the historical evidence section and avoid new external execution without separate authorization |
| Periodic2d defect work requires more than an exact parent capability pass | The retained parent package closes the exact synthetic parent-definition and represented-construction checklist, but generic Actions plus parent qualification do not supply historical authority/stops, Onsite Extraction and Covariance Controls, Defect-Model Discrimination, absolute isolation thresholds, or an authorized Finite-Domain Sensitivity Workflow | Use the qualified parents for the next faithful contract extraction only; keep the proposed 3,240-evaluation campaign and scientific size-selection claims deferred |

## New controlled-calculation program

The following calculations replace neither the monograph nor its historical evidence.
They provide new evidence for what the maintained library can calculate now.

### Mathieu1D direct finite reduction

**Readiness:** retained unsealed bounded synthetic execution.

`calculations/mathieu1d/executions/direct-finite-reduction-n64/` was recalculated by the
direct typed implementation. It records parent refinement, complete Fourier
reconstruction, symmetric truncation, explicit positive-weight direct fitting, route
comparison, Parseval, Hermiticity, sampled gaps, rank and conditioning, and disjoint
evaluation. A byte-owning independent verifier passes, and rendering consumes only its
authenticated typed projection. The predecessor runs have been removed from the live
tree and are not calculation or publication inputs. This execution remains illustrative
finite numerical evidence, not sealed evidence or scientific validation.

### M2 — one-dimensional multiband alignment and locality calculation

**Readiness:** calculated synthetic package reproducible; verification reconciliation
required before citing it as completely independently verified.

`Periodic1DMultibandAlignmentCalculator` composes the maintained frame, alignment,
projection, Fourier-transform, truncation, interpolation, and band-error Actions for a
gapped rank-two parent. The prospectively frozen package under
`calculations/ICMSEP2026/conference/paper_1/multiband-alignment/` retains a known
nonidentity periodic attack, explicit sewing and transport, projected operators,
complete block hoppings, gauge-resolved truncation, and disjoint withheld diagnostics.
The retained source and artifact hashes pass, the retained verifier reproduces its
record, and the calculation currently regenerates the retained result byte for byte.
However, the standalone verifier does not yet compare every encoded definition control
with the frozen input or enforce every frozen threshold, and the public library
verifier omits the retained hopping-Hermiticity channels. Until those gaps are
corrected with provenance preserved, describe the package as a reproducible calculated
synthetic result with incomplete independent-verification coverage. Exact pointwise
Procrustes recovery and the separately constrained one-global-unitary family remain
distinct. Neither channel establishes a general alignment optimizer, material
validity, or uncertainty bounds.

### M3 — constrained nonidentity admissible-set calculation

**Readiness:** complete bounded synthetic evidence package.

`Periodic1DConstrainedAdmissibleSetCalculator` composes the retained M2 baseline with
a prospectively frozen dimensionless two-parameter domain, nine global real rotations,
normalized spectral and operator losses, disjoint training and withheld meshes,
hopping-locality diagnostics, a feasible-witness route, and an analytic separation
certificate. The retained package under
`calculations/ICMSEP2026/conference/paper_1/constrained-admissible-sets/` has passing
source and artifact manifests, corrected public role verification, a standalone
verifier that rejects invalid definition controls, and a maximum reconstruction defect
below its frozen tolerance. The separate threshold-sensitivity package is explicitly
post hoc and independently verifies the source-manifest correlation and the quadratic
premises used by its analytic reduction. M3 establishes only the two retained outcomes
within the frozen synthetic family and thresholds; it does not supply a general
nonconvex alignment solution, physical threshold calibration, material validity, or
uncertainty quantification.

### M4 — two-dimensional represented-parent and common-space calculation

**Readiness:** maintained represented-parent and comparator Actions are available; the
periodic2d parity gate remains open for broader campaign claims.

Construct plane-wave and finite-difference representations of the same separable and
coupled cosine parents, transport them into one explicit common space, and report
spectral and operator refinement separately. Freeze comparison momenta, cutoff/grid
sequences, units, ordering, and energy zero before evaluating the confirmatory cases.

### M5 — two-dimensional shell and gauge-locality calculation

**Readiness:** implementation gap.

Extract maintained producer Actions for the rank-three composite frame, shell-resolved
hoppings, constrained gauge attacks, and withheld interpolation diagnostics. Reuse the
public model constructors and comparison objects; do not invoke calculation-local
historical runners as the new evidence route.

### M6 — topology and optimizer controls

**Readiness:** retained verification exists; fresh producer integration remains.

After M4 and M5, decide which QWZ, Hofstadter, Haldane, continuation, and optimizer-basin
controls materially test the rewritten claims. Keep topological obstruction, optimizer
convergence, and locality as separate questions. Do not rerun Wannier90 merely to
populate this work package.

## Manuscript rewrite order

1. **Appendix G:** revise ownership and procedure descriptions after M1; complete the
   substantive rewrite after M2 and M3.
2. **`chapters/operator-comparison.tex`:** replace generic alignment and subtraction language with the exact
   compatibility, frame-alignment, projected-operator, and common-space contracts.
3. **Appendix H:** revise represented-parent and common-space sections after M4; revise
   shell and gauge-locality sections after M5.
4. **`chapters/evidence-for-model-adequacy.tex`:** update the evidence taxonomy and failure modes using the new verifier
   and withheld-evidence boundaries.
5. **`chapters/current-evidence-boundary.tex`:** replace the present capability inventory with the new calculated
   outcomes only after their independent verifiers pass.
6. **`chapters/conclusions.tex`:** update conclusions last so that synthesis follows evidence.
7. Refresh `navigation-index.md`, `extraction-map.md`, and the conference-paper sources
   only after the monograph rewrite is internally consistent.

## Bounded repository-wide coverage corrections

The historical inspected-commit statement above is not refreshed by these
manuscript-only changes. A later review of Formal base
`95a0565deb19bf6522f858ce5118b2c58195c238` plus its eleven-path coordinate-algebra
overlay and KSD base `dac209a60aec502ae05fe84abd0c5eca23d3b4df` plus the captured
dirty sources found that the monograph was not a complete repository-wide
mathematical account. These additions address concrete narrative gaps; they do
not replace that review with a blanket completeness verdict.

| Source family / convention | Manuscript treatment | Remaining boundary |
|---|---|---|
| Formal library versus frozen KSD backend contracts | `sec:mechanization-library-versus-admission` in `chapters/mechanization-status.tex` | Supporting proof existence does not complete PRF-05 admission, independent backend review, runtime binding or physical validation; frozen table/status/citations unchanged |
| Canonical decreasing Formal spectrum versus ascending manuscript/Python arrays | `sec:training-spectral-order-bridge` in `chapters/hermitian-eigensystems.tex` | Full index reversal preserves multiplicities and maximum/RMS errors; weighted sampled normalized losses still need their own argument |
| Finite barrier and lead-amplitude matching | `chapters/bloch-periodic-finite-differences.tex`, `sec:lattice-barrier-matching` | Exact lattice recurrence and interface-coordinate algebra, not flux probabilities, continuum convergence or a material barrier |
| Finite Pareto, interval decisions and cutoff first-passing | `chapters/admissible-sets-and-certificates.tex`, `sec:admissible-finite-decisions` (Pareto/cost) and `sec:admissible-interval-cutoff` (intervals/cutoffs) | Common admitted finite family and justified enclosures required; first-passing needs all earlier allowed cutoffs rejected, not an assumed monotonic error curve |
| Normalized circle/product-torus and Bessel-zero analysis; maintained dependent-bond Bessel diagnostics | `chapters/composite-band-gauge-alignment.tex`, `sec:gauge-constrained-bessel`; supplementary `appendices/B-hilbert-schmidt-and-frobenius.tex`, `sec:bessel-truncation-bounds` | Independent-coordinate averages differ from constrained bond sums; exact conditional tail formulas do not certify SciPy/binary64 evaluation or its supplied margin |
| Synthetic strain/Bain geometry and common cell/state spaces | `chapters/periodic-geometry.tex`, `sec:synthetic-bain-geometry`; `chapters/bulk-representations.tex`, `sec:synthetic-bain-common-space`; authoritative `calculations/periodic3d_rankN_strain/geometry-common-state-space.md` | Exact finite-quotient applicability and unit conventions, not selected operator/execution parameters or material strain validation; other rank/lattice-specific instances remain with their protocols |

These are bounded family-level treatments, not declaration-by-declaration closure
of every partial family or a complete account of every API and campaign instance.
Historical source hashes, execution records, reviews and the conjugate-linear
coordinate-algebra source binding remain historical; no such binding is silently
refreshed after these additions. Immutable publication provenance and independent
semantic review remain outstanding.

### Relied-on statements and implementation boundaries

This table covers the ordering bridge and additional source families, now placed
with their domain chapters and supplementary Appendix B as listed above.
Appendix N has been retired without expanding source coverage. Formal module
paths below are relative to `ProjectKoios/`; KSD Python paths are relative to
`python/src/ksdft2effmass/`. Statements were inspected, not freshly compiled.
A source correspondence is not PRF-05 admission or an authenticated runtime
proof. This table does not reclassify whole partial families as complete.

| Manuscript claim | Exact owning declarations / API | Conditions and unmatched scope |
|---|---|---|
| Canonical ordered carrier and paired errors | `BandGauge/Foundations/HermitianSpectralError.lean`: `orderedHermitianEigenvalues`, `orderedHermitianEigenvalues_antitone`, `orderedEigenvalueMaxError`, `orderedEigenvalueRmsError`, `orderedEigenvalueRmsError_sq`, `orderedEigenvalueRmsError_le_maxError` | Finite common complex Hermitian matrix index type; maximum/RMS require nonempty dimension. Full ascending-index reversal is the manuscript's hand argument, not a new Lean conversion of Python arrays. |
| Maximum/Weyl bound | `BandGauge/Foundations/HermitianEigenvaluePerturbation.lean`: `orderedEigenvalueMaxError_le_l2OperatorNorm` | Scoped Euclidean `L2Operator` norm, not rank-normalized Frobenius norm; exact matrices only. |
| Hoffman--Wielandt and normalized RMS | `BandGauge/Foundations/HermitianEigenvalueRmsPerturbation.lean`: `orderedHermitianEigenvalue_sqSum_le_entrywiseFrobenius`, `orderedEigenvalueRmsError_sq_le_entrywiseFrobeniusAverage`; `BandGauge/Projection/OrderedSpectralRmsCompression.lean`: `orderedEigenvalueRmsError_le_normalizedFrobenius`, `matrixFrobeniusNorm_sq_eq_sum_entry` | Hermitian matrices and nonempty finite common index type; entrywise Frobenius norm. Weighted sampled normalized campaign losses require separate aggregation. |
| Constant-region recurrence and dispersion | `QuantumMechanics/FiniteDifference/ConstantPotential1D.lean`: `constantPotentialResidualAt`, `SatisfiesConstantRegionDispersion`, `constantPotentialResidualAt_exponentialMode_eq_zero`, `constantRegionTransferMatrix`, `transferState_add_one_eq_mulVec_of_residual_eq_zero` | Symbolic complex onsite/energy, nonzero root and unit nondimensional kinetic coefficient. Physical energy scale remains external. |
| Finite barrier transfer | `QuantumMechanics/FiniteDifference/FiniteBarrier1D.lean`: `finiteBarrierPotential`, `finiteBarrierTransferMatrix`, `det_finiteBarrierTransferMatrix`, `transferState_barrierWidth_eq_finiteBarrierTransferMatrix_mulVec` | Natural width including zero; zero residual at every barrier site. Determinant one does not imply Euclidean unitarity or flux conservation. |
| Interface coordinates and matching | `QuantumMechanics/FiniteDifference/BarrierMatching1D.lean`: `leadInterfaceMatrix`, `SatisfiesFiniteBarrierAmplitudeMatching`, `finiteBarrierAmplitudeMatching_right_unique`, `exists_finiteBarrierAmplitudeMatching_right`, `satisfiesLeftIncidentFiniteBarrierMatching_zero_width` | Existence/uniqueness of right coordinates for fixed left data requires noncoincident reciprocal right roots. This is not the incident/reflected/transmitted boundary-value solution. |
| Efficient improver and feasible-front sufficiency | `BandGauge/Decision/FinitePareto.lean`: `WeaklyImproves`, `Dominates`, `ParetoEfficient`, `ThresholdFeasible`, `exists_paretoEfficient_weaklyImproves`, `exists_thresholdFeasible_iff_exists_paretoEfficient_thresholdFeasible` | Finite decision type, preorder-valued objectives; structural admission precedes numerical ordering. The main chapter's finite-candidate comparison starts with nonnegative real channels. Its positive-weight scalarization observation is a hand argument, not a mapped Formal theorem here. |
| Specification-equivalent finite checks | `BandGauge/Certificates/FinitePareto.lean`: `checkDominates_eq_true_iff`, `checkThresholdFeasible_eq_true_iff`, `paretoEfficientMask_eq_true_iff` | Decidable finite inventories/objectives and the statements' order assumptions. Not a new KSD implementation of these Lean checks. |
| Upper-budget interval dispositions | `BandGauge/Certificates/IntervalDecision.lean`: `IntervalEstimate.Valid`, `IntervalEstimate.Contains`, `classifyUpperBound_accepted_sound`, `classifyUpperBound_rejected_sound`, `classifyUpperBound_eq_unresolved_iff` | Actual containment is a premise. Invalid endpoint order receives classifier rejection but cannot enclose the value and supplies no physical-error rejection witness. Not the silicon strict lower-bound rank predicate. |
| First-passing cutoff | `BandGauge/Decision/FiniteCutoff.lean`: `IsFirstPassing`, `exists_isFirstPassing`, `isFirstPassing_unique`; `BandGauge/Certificates/IntervalDecision.lean`: `classifyFirstPassing_accepted_sound` | Finite allowed inventory, linear order and actual passing witness. Classification additionally requires sound accepted/rejected per-cutoff statuses and rejection of every earlier allowed cutoff. No error monotonicity is inferred. |
| Normalized torus factorization | `BandGauge/Fourier/Torus/NormalizedProduct.lean`: `normalizedProductTorusMeasure_univ`, `normalizedProductTorusAverage_one`, `normalizedProductTorusAverage_separable`, `normalizedProductTorusAverage_exp_separablePhase` | Normalized product measure and coordinate-separable fields/phases. The Fourier/gauge discussion uses continuous sine phases; dependent bonds do not automatically provide independent coordinate factors. |
| Circle average and order-zero Bessel function | `BandGauge/Fourier/Torus/NormalizedCircleBessel.lean`: `unitAddCircleSine`, `integral_exp_oneCircleSinePhase_eq_besselJZero`; `BandGauge/SpecialFunctions/BesselJZeroIntegral.lean`: `besselJZero_eq_tsum`, `fullAngleCosineExponentialKernel_eq_besselJZero` | Real circle amplitude for the integral identity. General integer-order expansions and dependent-bond remainder derivations are hand analysis here; no mechanization of the runtime kernel or its roundoff is claimed. |
| Dependent-bond diagnostic owners | `band_equivalence_hopping_locality/constrained_bessel.py`: exported `ConstrainedBesselZeroModeRequest`, `ConstrainedBesselZeroModeDiagnostic.result`, `ConstrainedBesselTailRequest`, `ConstrainedBesselTailDiagnostic.result` | `ConstrainedBesselKernel` is an implementation detail, not an advertised public import. Resource caps, SciPy/binary64 values and the supplied margin remain diagnostic boundaries, not a rigorous interval certificate. |
| Fixed Bain map and finite quotient | `Crosswalks/PhysKit/FccBainQuotientAdmission.lean`: `bainMixedModuliAdmissionCertificate_iff`, `bain_integerDiagonalLattice_quotientMap_bijective`; `periodic3d/rankN/bain_quotient_admission.py`: `periodic3d_bain_finite_quotient_is_admitted`, `Periodic3DBainFiniteQuotientAdmissionCertificate` | Fixed integer matrices, positive built-in-integer period triple, equal second/third periods and first dividing second. Python mirrors arithmetic applicability; no mesh/result authentication or physical response follows. |
| Metric path, offsets and common fiber | Calculation-owned `calculations/periodic3d_rankN_strain/geometry-common-state-space.md` | Synthetic length unit, fixed orientation and an internal `2r` fiber without an unselected geometry-label factor. Geometry/state-space selection is not execution authority or an elasticity/material theorem. |

### Finite compression and error-bound refinement

This additional comparison uses merged KSD `1029d17a4e4c807e3f86e2137ef88fdffab8aa18`
and Formal `5dd2dca2853391e35732f4049b8bab44561ed35c`. The new exposition is
`chapters/projection-and-retained-spaces.tex`, section
`sec:training-compression-perturbation`. Formal paths in this table are relative
to `ProjectKoios/BandGauge/Projection/`. Source statements were inspected; no
new Lean build or CI is claimed. The table maps the seventeen principal theorem
declarations in these four modules, not the entire projection family.

| Manuscript claim | Owning module and exact declarations | Conditions and limits |
|---|---|---|
| Explicit mixed norms and product inequalities | `MixedNormCompression.lean`: `matrixFrobeniusNorm`, `matrixL2OperatorNorm`, `frob_mul_le_op_mul_frob`, `frob_mul_le_frob_mul_op`, `matrixL2OperatorNorm_le_matrixFrobeniusNorm` | Compatible finite complex matrices; Euclidean operator norm versus unnormalized entrywise Frobenius norm. The hand proof uses column sums and adjoints, not an entrywise maximum norm. |
| Retained-coordinate operator-norm stability, including fixed right-unitary coordinates | `ApproximateCompression.lean`: `compression_difference_l2OperatorNorm_le`, `compression_rightUnitaryFrame_l2OperatorNorm_le` | Exact orthonormal frames, common ambient operator and retained labels; nonempty retained dimension. No optimal gauge or physical identification is inferred. |
| Retained-coordinate Frobenius stability, including fixed right-unitary coordinates | `MixedNormCompression.lean`: `compression_difference_frob_le`, `compression_rightUnitaryFrame_frob_le` | Same exact frame hypotheses; operator scale is Euclidean operator norm, frame defect is unnormalized Frobenius norm. |
| Ambient projector-sandwich stability | `ApproximateCompression.lean`: `projector_sandwich_difference_l2OperatorNorm_le`; `MixedNormCompression.lean`: `projector_sandwich_difference_frob_le` | Ambient square matrices and projector mismatch; not a replacement for the retained-coordinate difference. Each embedding has its own zero action on its complement. |
| Reconstruction residual, closure, and reference-zero bound | `ApproximateCompression.lean`: `frameCompressionLeakage`, `frameCompressionLeakage_eq_zero_iff`, `frameCompressionLeakage_eq_zero_iff_exists_retained_action`; `MixedNormCompression.lean`: `leakage_frob_le_of_reference_zero` | The residual/reproduction equivalence is algebraic even without orthonormality. The range-invariance equivalence requires exact isometry. The norm bound additionally assumes an exactly invariant reference. The manuscript's nonorthonormal counterexample prevents dropping that premise. |
| Maximum ordered spectral error | `OrderedSpectralCompression.lean`: `compression_orderedEigenvalueMaxError_frob_le`, `compression_rightUnitaryFrame_orderedEigenvalueMaxError_frob_le` | Hermitian ambient operator and exact orthonormal frames. No division by square root of retained rank in a maximum-error bound. The displayed stronger operator-frame bound also follows by combining Weyl with the operator-norm compression estimate. |
| RMS ordered spectral error | `OrderedSpectralRmsCompression.lean`: `orderedEigenvalueRmsError_le_normalizedFrobenius`, `compression_orderedEigenvalueRmsError_frob_le`, `compression_rightUnitaryFrame_orderedEigenvalueRmsError_frob_le` | Hermitian common-index matrices; positive retained dimension. RMS is over retained eigenvalues, not ambient coordinates or reciprocal samples. The full-order reversal remains the hand bridge to the decreasing Formal carrier. |

Supporting public lemmas supply norm positivity, adjoint and triangle properties,
column/entry norm identities, frame/projector contraction, exact difference
identities, and Hermiticity after unitary pullback. Five private mixed-norm
helpers implement column and leakage-product estimates; they are not five
additional scientific principles. The four modules contain 43 declarations
including these private helpers: three definitions, seventeen theorems,
eighteen public supporting lemmas, and five private lemmas. This accounting is
not a declaration-by-declaration proof audit or exhaustive coverage completion.
The energy-shift observation and synthetic counterexamples are hand arguments,
not additional mapped Formal declarations.

On the KSD side, `hamiltonian/subspaces.py` owns the real
`OrthogonalSpectralSubspace` coordinate maps and checks its Gram matrix within a
binary64 tolerance, not as an exact equation. `analysis/bound_subspaces.py`
constructs projectors only after complete spectral selection; an empty selection
has no projector, rather than a positive-rank frame to which the RMS theorem
applies. The nominal `SubspaceReduction` base owns no numerical theorem,
tolerance, or acceptance policy. None of these interfaces alone authenticates
the hypotheses of the exact compression estimates, a physical retained sector,
or a complete parent-qualified retained-operator owner. No Python behavior or
scientific gate is changed by this refinement. Wider error-bound, subspace,
and repository-wide coverage audits remain unfinished.

### Finite residual-channel refinement

This residual refinement starts from merged KSD
`1029d17a4e4c807e3f86e2137ef88fdffab8aa18` and compares Formal
`5dd2dca2853391e35732f4049b8bab44561ed35c`. It adds the exposition in
`chapters/operator-comparison.tex`, section
`sec:operator-finite-residual-channels`. The residual and compression
refinements were independently reviewed as separate candidates; this integration
includes both without changing their mathematical exposition. Formal paths below
are relative to `ProjectKoios/BandGauge/`. Statements were inspected, not newly
compiled; no Lean CI or build is claimed.

| Manuscript claim | Exact owning declarations | Conditions and unmatched scope |
|---|---|---|
| Finite fields, signed channels and norm summaries | `Hilbert/ResidualChannels.lean`: `FiniteResidualField`, `interpolationResidual`, `truncationResidual`, `totalResidual`, `finiteMaximumNorm`, `finiteRootMeanSquareNorm`, `finiteMaximumNorm_eq_sup`, `finiteRootMeanSquareNorm_eq` | Common finite inventory and value space. Normed-group generality in Formal; the manuscript uses normed vector spaces and a nonempty inventory. Empty RMS under totalized division is not a zero-error observation. |
| Two-increment identity and triangle bounds | `Hilbert/ResidualChannels.lean`: `totalResidual_eq_add`, `norm_totalResidual_le_add`, `finiteMaximumNorm_totalResidual_le_add`, `finiteRootMeanSquareNorm_totalResidual_le_add` | Three fields, two increments, one total. Exact field addition does not imply addition of scalar errors or squared losses. |
| Four-stage identity and triangle bounds | `Hilbert/FourStageResidualChannels.lean`: `FourStageResidualFields`, `conversionResidual`, `totalResidual_eq_interpolation_add_conversion_add_truncation`, `norm_totalResidual_le_three`, `finiteMaximumNorm_totalResidual_le_three`, `finiteRootMeanSquareNorm_totalResidual_le_three` | Four fields in one comparison space; three increments. No conversion implementation, alignment, uncertainty independence or physical error budget is authenticated. |
| Exact finite truncation channel and power | `Fourier/Residual/Channels.lean`: `truncationResidual_fourierReconstruction_eq`, `finiteFourierPower_truncationResidual_eq_omitted`, `finiteMatrixFrobeniusPower_truncationResidual_eq_omitted` | Full finite abelian character transform; power is cardinality times omitted coefficient power. Hilbert-valued norm or explicit entrywise matrix Frobenius power, not an unspecified ambient matrix norm. |
| RMS truncation normalization | `Fourier/Residual/Channels.lean`: `finiteMatrixFrobeniusRootMeanSquare`, `finiteRootMeanSquareNorm_truncationResidual_eq_sqrt_omitted`, `finiteRootMeanSquareNorm_truncationResidual_sq_eq_omitted`, `finiteMatrixFrobeniusRootMeanSquare_truncationResidual_eq_sqrt_omitted`, `finiteMatrixFrobeniusRootMeanSquare_truncationResidual_sq_eq_omitted` | Nonempty finite sample group; uniform finite averaging cancels transform cardinality. The manuscript specializes the matrix formulas to square retained matrices; Formal also allows rectangular matrices. |
| Pointwise and maximum coefficient-tail bounds | `Fourier/Residual/Channels.lean`: `norm_truncationResidual_fourierReconstruction_le_omitted`, `finiteMaximumNorm_truncationResidual_le_omitted` | Unit-modulus reconstruction phases and a specified norm on a complex normed value space. One-norm coefficient tail bounds the maximum; squared coefficient power is not itself a maximum-error bound. |
| Constant and uniform rank-two normalization | `Fourier/Residual/RankTwoWeightedBridge.lean`: `rankTwoWeightedFrobeniusSq_const_eq_coefficient_mul_power`, `omittedRankTwoWeightedFrobeniusPower`, `rankTwoWeightedFrobeniusTruncationResidual_eq`, `uniformFiniteWeight`, `uniformFiniteWeight_pos`, `uniformRankTwoWeightedFrobeniusTruncationResidual_eq` | The bridge specializes the squared rank-two loss, with coefficient `weight/(2*energyRef^2)`. The manuscript takes nonnegative weights and a positive energy scale; constant-weight algebraic identities in Formal have weaker scalar hypotheses. Uniform averaging is not arbitrary quadrature. |

These four modules contain eleven definitions/abbreviations/structures and
twenty-three theorems. The table covers those declarations' roles, not a fresh proof-body or
trusted-base audit. The auxiliary `Hilbert/WeightedFrobenius.lean` definitions
`rankTwoFrobeniusCoefficient` and `rankTwoWeightedFrobeniusSq` fix the rank-two
coefficient. `Fourier/FiniteAbelian/Transform.lean` definitions
`finiteCharacterPhase`, `finiteFourierCoefficient`, and
`finiteFourierReconstruction` fix positive reconstruction and normalized
conjugate-phase coefficients. No blanket coverage of those auxiliary modules
is claimed.

Weighted RMS triangle inequalities, the scalar cancellation example, and the
general-rank normalized Parseval substitution are hand arguments in this
refinement. They are not newly mechanized weighted residual algorithms. The
existing scalar and matrix Fourier discussions remain valid and are reused;
only the deliberate truncation channel gets the stated tail identity. Other
channels, runtime API correspondence, native input uncertainty and campaign
admission require separate evidence. No Python behavior or scientific gate is
changed, and the wider coverage audit remains unfinished.

### Finite-frame and exact-gauge refinement

This bounded comparison continues from the consolidated compression/residual
candidate, based on KSD `1029d17a4e4c807e3f86e2137ef88fdffab8aa18`, against
Formal `5dd2dca2853391e35732f4049b8bab44561ed35c`. The frame and known-gauge
ideas were already present; the additions make their hypothesis boundaries,
composition order, arbitrary-rank recovery and source correspondence explicit.
The new primary locations are `sec:training-exact-frame-identities` in
`chapters/projection-and-retained-spaces.tex` and
`sec:training-exact-gauge-contracts` in
`chapters/composite-band-gauge-alignment.tex`. Formal paths below are relative
to `ProjectKoios/BandGauge/Alignment/`. No new Lean build or CI is claimed.

| Manuscript treatment | Exact owning declarations | Conditions and limits |
|---|---|---|
| Rectangular frame, isometry, right action, compression and reconstruction vocabulary | `FiniteFrame.lean`: `ComplexFrame`, `IsOrthonormalFrame`, `frameProjector`, `rightUnitaryFrame`, `compressOperator`, `reconstructCompressedOperator` | A frame array maps retained coefficients to ambient coefficients. `frameProjector` is named as a frame product even when isometry is not assumed; the name does not certify projector algebra. |
| Frame-product and congruence identities without orthonormality | `FiniteFrame.lean`: `frameProjector_isHermitian`, `compressOperator_isHermitian`, `reconstructCompressedOperator_eq_projector_sandwich`, `frameProjector_rightUnitaryFrame`, `compressOperator_rightUnitaryFrame`, `reconstructCompressedOperator_rightUnitaryFrame` | Hermiticity of the ambient operator is needed only for Hermiticity of its compression. The right-frame identities use an exact unitary, not exact column isometry; a congruence formula alone is not the coordinate-action law in nonorthonormal coordinates. |
| Qualified orthonormal-frame consequences | `FiniteFrame.lean`: `frameProjector_mul_self`, `rightUnitaryFrame_isOrthonormal`, `frameProjector_mul_frame`, `compressOperator_frameProjector` | Exact column isometry suffices for idempotence, fixing the frame, retained identity and preservation under right unitary action. No converse from idempotence to column orthonormality is asserted. |
| General known-gauge construction and inverse recovery | `ExactGaugeConstruction.lean`: `rightUnitaryFrame_mul_conjTranspose`, `spectrum_rightGaugeConjugate_unitary`, `rightGaugeConjugate_conjTranspose_recover`, `exactUnitaryGaugeConstruction` | Supplied exact unitary and, for the packaged construction, an orthonormal reference frame. Reference retained operator is arbitrary and need not be a compression or diagonal/Hermitian matrix. Formal asserts equality of complex spectral sets; the manuscript's characteristic-polynomial/multiplicity argument is hand analysis, not an extra source claim. |
| Convention identity and derived dimension | `GaugeIdentity.lean`: `GaugeGroupFamily`, `GaugeActionSide`, `GaugeInnerProductConvention`, `FiniteGaugeAlignmentIdentity`, `FiniteGaugeAlignmentIdentity.representedDimension`, `euclideanRightUnitaryIdentity`, `euclideanRightUnitaryIdentity_representedDimension` | The source supports unitary family, Euclidean convention and the implemented right action. The retained type determines dimension. A `left` vocabulary constructor does not implement an ambient or retained left action; a convention label does not prove a frame Gram equation. |
| Bare metric equation and closure | `GaugeIdentity.lean`: `IsMetricUnitary`, `unitary_isMetricUnitary_identity`, `identity_isMetricUnitary`, `IsMetricUnitary.mul` | Identity and multiplication closure are algebraic and do not require positivity. The manuscript separates this predicate from the positive-definite state-Gram and equal-dimensional isometry interpretation already developed in Chapter 9. No metric-aware optimizer or runtime verifier is supplied by the predicate. |
| Right congruence, composition order and adjoint compatibility | `GaugeIdentity.lean`: `rightGaugeConjugate`, `compressOperator_rightUnitaryFrame_eq_rightGaugeConjugate`, `rightGaugeConjugate_one`, `rightGaugeConjugate_mul`, `rightGaugeConjugate_conjTranspose`, `rightGaugeConjugate_isHermitian` | Identity, composition and adjoint compatibility hold for arbitrary square gauge arrays; Hermiticity preservation needs Hermitian input, not unitarity. The compression alias uses a unitary right action. None of those weaker algebraic statements alone establishes spectral preservation or physical alignment. |

These three modules contain 37 declarations: fourteen definitions, abbreviations,
inductives or structures; twenty-one theorems; and two lemmas. The table maps
all their roles, not a new proof-body or trusted-base audit. The manuscript
uses positive dimensions for its reconstruction examples; the source carrier
and metadata contracts can also express empty retained index types. That is
not nonempty physical-state or campaign admission evidence.

The characteristic-polynomial derivation, degenerate-metric and nonunitary
counterexamples, and positive-Gram injectivity explanation are explicit hand
arguments. They are not additional mechanized declarations in these modules.
Known inverse recovery, exact isometry and convention metadata remain distinct
from unknown gauge recovery, runtime tolerance checks, objective selection,
smoothness, physical model adequacy and PRF-05 admission. The frozen contract
status/citation block and historical proof bindings are not changed. Wider
coverage and cross-owner runtime correspondence remain unfinished.

### Rank-two foundations and harmonic-loss refinement

This bounded audit continues from the reviewed 580-page frame/gauge candidate,
based on KSD `1029d17a4e4c807e3f86e2137ef88fdffab8aa18`, against Formal
`5dd2dca2853391e35732f4049b8bab44561ed35c`. The restricted shift-and-splitting
family, known-gauge invariance and general spectral-error normalizations were
already present. The new treatments are `sec:admissible-rank-two-pauli` and
`sec:admissible-rank-two-harmonic` in
`chapters/admissible-sets-and-certificates.tex`. Paths below are relative to
`ProjectKoios/BandGauge/Foundations/`. No new Lean build or CI is claimed.

| Manuscript claim | Exact owning declarations | Conditions and unmatched scope |
|---|---|---|
| Canonical traceless Pauli representation | `RankTwoPauli.lean`: `rankTwoPauliMatrix`, `rankTwoPauliX`, `rankTwoPauliY`, `rankTwoPauliZ`, `eq_rankTwoPauliMatrix_of_conjTranspose_eq_self_of_trace_eq_zero` | Real Pauli coordinates; Hermiticity and zero trace for the three-coordinate reconstruction. The upper off-diagonal imaginary part has a minus sign in the `y` extractor. The source `z` extractor alone is not the general nontraceless half-difference. |
| Real rotation, doubled-angle law and Frobenius pairing | `RankTwoRotation.lean`: `rankTwoRealRotation`; `RankTwoPauli.lean`: `rankTwoRealRotation_conjTranspose_mul_pauli_mul`, `rankTwoPauliMatrix_frobeniusCorrelation` | Real `SO(2)` rotation embedded in complex `U(2)`, right conjugation, fixed Pauli convention. Pairing is twice the Euclidean coefficient pairing. No physical-spin or orbital interpretation follows. |
| General Hermitian form and canonical bands | `RankTwoSpectralPerturbation.lean`: `rankTwoHermitianMatrix`, `rankTwoBandRadius`, `rankTwoLowerBand`, `rankTwoUpperBand`, `rankTwoHermitianMatrix_conjTranspose`, `rankTwoLowerBand_mem_spectrum`, `rankTwoUpperBand_mem_spectrum`, `eq_rankTwoHermitianMatrix_of_conjTranspose_eq_self`, `rankTwoLowerBand_le_upperBand` | Supplied real scalar/Pauli coordinates or Hermitian input. The manuscript's determinant argument supplies the complete two-root picture with multiplicity; the named membership theorems alone are not an eigensolver or array-ordering certificate. Degenerate eigenvectors are not selected. |
| Frobenius distance and maximum ordered-band perturbation | `RankTwoSpectralPerturbation.lean`: `rankTwoHermitianMatrix_frobeniusSq_sub`, `rankTwo_max_band_error_le_frobenius` | Common orthonormal coordinates and energy convention; unnormalized entrywise Frobenius norm. General maximum error cannot use the rank-normalized norm. The manuscript's exact maximum/RMS formulas and equal-trace strengthening are explicit hand consequences, not stronger mapped source theorems. |
| Exact rank-two conjugation and invariants | `RankTwoConjugation.lean`: `RankTwoMatrix`, `RankTwoUnitary`, `unitaryConjugateRankTwoMatrix`, `spectrum_unitaryConjugateRankTwoMatrix`, `trace_unitaryConjugateRankTwoMatrix`, `det_unitaryConjugateRankTwoMatrix`, `trace_rankTwoHermitianMatrix`, `det_rankTwoHermitianMatrix` | Complex spectral set, trace and determinant preservation under a supplied exact unitary; generic matrix invariants do not require Hermiticity. The scalar/Pauli trace and determinant statements use real coordinates. |
| Canonical coordinate-band and finite-field invariance | `RankTwoConjugation.lean`: `rankTwoScalar_eq_of_unitaryConjugation`, `rankTwoBandRadius_eq_of_unitaryConjugation`, `rankTwoLowerBand_eq_of_unitaryConjugation`, `rankTwoUpperBand_eq_of_unitaryConjugation`, `rankTwoBands_eq_of_unitaryConjugation`, `rankTwoFiniteBandFields_eq_of_pointwiseUnitaryConjugation` | Exact post-conjugation coordinate equality is an explicit premise. Pointwise fields use supplied index and unitary data, not an authenticated momentum mesh, smooth gauge, band tracker or physical identification. |
| Scalar harmonic bound and attaining half-angle | `HarmonicOptimization.lean`: `secondHarmonicValue`, `secondHarmonicMaximum`, `secondHarmonicMaximizingAngle`, `secondHarmonicValue_le_maximum`, `secondHarmonicValue_maximizingAngle` | Arbitrary real coefficients, full real-angle family, exact complex argument. The flat case is included; an attaining angle is not a uniqueness theorem or a runtime `atan2` contract. |
| Canonical half-open angle | `HarmonicOptimization.lean`: `canonicalSecondHarmonicMaximizingAngle`, `canonicalSecondHarmonicMaximizingAngle_mem`, `secondHarmonicValue_canonicalMaximizingAngle` | Exact endpoint replacement from the raw argument half-angle to `[-pi/2,pi/2)` preserves attainment. It is not a tolerance-based branch-cut rule or a restriction to a frozen finite family. |

The five modules contain 47 declarations: 41 public declarations (fourteen
definitions, two abbreviations and twenty-five theorems) plus six private
supporting declarations. In `RankTwoSpectralPerturbation.lean`, the private
`RankTwoPauliVector`, `rankTwoPauliVector`, `rankTwoBandRadius_eq_norm`,
`rankTwoBandRadius_sq`, `lower_band_error_le_coefficient_frobenius` and
`upper_band_error_le_coefficient_frobenius` implement Euclidean-vector/radius
and component-bound proof steps. They are not advertised public APIs or six
additional physical principles. This accounts for source roles, not a fresh
proof-body or trusted-base audit.

The weighted matrix-to-harmonic reduction, its loss-minimization interpretation,
full two-root determinant argument, exact band-error formulas and equal-trace
strengthening are hand derivations. The source's scalar harmonic optimizer
must not be represented as a mechanized full-unitary or campaign optimizer.
Existing restricted-family bounds, alignment lists, numerical tolerances,
scientific gates, frozen PRF-05 status/citations and historical proof bindings
are unchanged. Wider source coverage, runtime correspondence and physical
validation remain unfinished.

### Weighted Frobenius and quadratic-loss refinement

This bounded audit continues from the reviewed 583-page candidate, based on KSD
`1029d17a4e4c807e3f86e2137ef88fdffab8aa18`, against Formal
`5dd2dca2853391e35732f4049b8bab44561ed35c`. The new exposition is
`sec:admissible-weighted-loss-bridge` and
`sec:admissible-quadratic-premises` in
`chapters/admissible-sets-and-certificates.tex`. Existing RMS and generic
ellipse formulas remain; the threshold statement now explicitly requires a
nonnegative budget before squaring. Formal paths below are relative to
`ProjectKoios/BandGauge/`. Statements were inspected, not freshly compiled;
no Lean build or CI is claimed.

| Manuscript treatment | Exact owning declarations | Conditions and unmatched scope |
|---|---|---|
| Rank-two weighted fields, squared norm and real correlation | `Hilbert/WeightedFrobenius.lean`: `RankTwoMatrixField`, `rankTwoFrobeniusCoefficient`, `rankTwoIdentityMatrixField`, `rankTwoWeightedFrobeniusSq`, `rankTwoWeightedFrobeniusCorrelation` | Source coefficient is `weight/(2*energyRef^2)`. Manuscript substitutes normalized weights `p_j=w_j/W` and positive energy scale. Energy-valued fields give dimensionless powers; identity-field power has inverse-squared-energy units. |
| Positivity, correlation bound, common power and exact identities | `Hilbert/WeightedFrobenius.lean`: `rankTwoWeightedFrobeniusSq_nonneg`, `abs_rankTwoWeightedFrobeniusCorrelation_le`, `rankTwoWeightedFrobeniusSq_unitary_conjugate`, `abs_rankTwoWeightedFrobeniusCorrelation_le_commonPower`, `rankTwoWeightedFrobeniusSq_linear_combination`, `rankTwoWeightedFrobeniusCorrelation_identity_eq_zero` | Positivity/Cauchy--Schwarz/common-power bound require nonnegative weights and nonzero scale. Unitary invariance, real polarization and trace cancellation are algebraic identities with weaker scalar hypotheses. With zero weights, the square root of the power is a seminorm; the power is its square. This does not amend frozen positive weights. |
| Matrix-residual bridge | `Hilbert/OperatorLossBridge.lean`: `rankTwoOperatorResidual`, `rankTwoOperatorMatrixLossSq`, `rankTwoOperatorMatrixLossSq_eq_expansion`, `rankTwoOperatorMatrixLossSq_eq_quadratic`, `rankTwoOperatorMatrixLossSq_eq_rankTwoAlignedOperatorLossSq` | Normalized weight sum, nonzero scale and pointwise traceless splitting fields; common powers/correlation are additional premises for reduction. The normalized-correlation form requires positive common power. Hermitian fields and common scalar reference cancellation in the manuscript qualify the physical matrix interpretation; the source algebra itself needs no Hermiticity. |
| Centered spectral-residual bridge | `Hilbert/SpectralLossBridge.lean`: `RankTwoSpectralField`, `rankTwoWeightedSpectralPower`, `rankTwoSpectralResidual`, `rankTwoSpectralFieldLossSq`, `rankTwoSpectralFieldLossSq_eq_expansion`, `rankTwoSpectralFieldLossSq_eq_rankTwoSpectralLossSq` | Normalized weights, nonzero scale, pointwise centering and supplied power. Identifying the algebraic residual with the candidate-versus-target sorted-band loss additionally requires the same ordered centered eigenvalues for reference and target at each sample, matching scalar reference parts, and the frozen positive-splitting/order convention. Equal aggregate powers alone do not supply that premise; the source does not authenticate eigenvalue arrays. |
| Reduced squared losses, normalized correlation and floor | `Geometry/RankTwoLoss.lean`: `RankTwoParameter`, `rankTwoSpectralLossSq`, `rankTwoAlignedOperatorLossSq`, `rankTwoNormalizedCorrelation`, `abs_rankTwoNormalizedCorrelation_le_one`, `irreducibleOperatorFloor_le_rankTwoAlignedOperatorLossSq`, `rankTwoIrreducibleOperatorFloor_nonneg`, `rankTwoAlignedOperatorLossSq_nonneg`, `rankTwoSpectralLossSq_nonneg`, `rankTwoAlignedOperatorAdmissibleSet_eq_empty_of_sq_lt_floor` | Scalar loss formulas do not themselves supply matrix correspondence. Positive power is needed for normalized correlation; nonnegative curvature and bounded correlation ensure a nonnegative floor. A full-plane floor is not automatically the attained minimum on a domain excluding its center. |
| Real losses and squared thresholds | `Geometry/RankTwoLoss.lean`: `rankTwoSpectralLoss`, `rankTwoAlignedOperatorLoss`, `rankTwoSpectralLoss_sq`, `rankTwoAlignedOperatorLoss_sq`, `rankTwoSpectralLoss_le_iff_sq_le_sq`, `rankTwoAlignedOperatorLoss_le_iff_sq_le_sq` | Radicands must be nonnegative to square a real square root back to the loss formula. The threshold equivalences require a nonnegative real budget; a negative budget is empty, not equivalent to its squared test. |
| Qualified radius and reduced ellipse inequalities | `Geometry/RankTwoLoss.lean`: `rankTwoOperatorRadius`, `rankTwoSpectralLoss_le_iff_ellipse`, `rankTwoOperatorRadius_sq`, `rankTwoAlignedOperatorLoss_le_iff_ellipse` | Operator radius recovers its radicand only when budget squared is at least the floor. Negative radicand means empty sublevel, not zero-radius feasibility. Proper-ellipse interpretation additionally needs strictly positive curvature; source scalar inequalities permit degenerate nonnegative curvature. |

This treatment maps all public declarations in the three Hilbert modules and
only the first twenty declarations of `Geometry/RankTwoLoss.lean`, ending at
`rankTwoAlignedOperatorLoss_le_iff_ellipse`. That inspected subset contains
42 public declarations (three abbreviations, fifteen definitions and twenty-four
theorems) and sixteen private supporting declarations (two definitions and
fourteen theorems). Private helpers implement weighted-vector, trace, identity
and polarization steps; they are not additional physical principles or public
runtime APIs. Remaining full-ellipse distance/intersection, rectangle and
separation results, generic admissible-set/ball modules and certificate checkers
are not newly audited here. No whole 98-declaration geometry-family completion
is asserted.

Generic least-squares curvature/range arguments, singular sublevels, constrained
centers and the open-positive-scale infimum are hand analysis. The exact scalar
and matrix bridges do not authenticate runtime weights, trace centering, equal
powers, meshes, uncertainty independence, finite thresholds or minimizer
attainment in a declared campaign domain. Historical source bindings, frozen
PRF-05 status/citations, scientific gates and production behavior remain
unchanged. Wider coverage and physical validation remain open.

## Rank-two full-ellipse and rectangle statement refinement

Section `sec:admissible-rank-two-ellipse-box` supplies the remaining geometry
of `ProjectKoios/BandGauge/Geometry/RankTwoLoss.lean`. This follows, rather than
retroactively enlarges, the preceding twenty-declaration scalar/sublevel slice.
Source statements were inspected; no fresh Lean build or proof-body audit is
claimed. Coordinate 0 is dimensionless shift `s`, coordinate 1 splitting scale
`q`; the distance is ordinary Euclidean distance in these original coordinates.

| Manuscript treatment | Exact owning declarations in `Geometry/RankTwoLoss.lean` | Premises and boundary |
|---|---|---|
| Full filled ellipse definitions | `rankTwoFullSpectralEllipse`, `rankTwoFullOperatorEllipse` | Definitions use squared supplied radii. The geometric overlap/distance theorems require positive curvature and nonnegative radii; negative loss budgets and negative operator-radius radicands must already have been handled. |
| Necessary compatibility and strict disjointness | `sqrt_mul_abs_centerSeparation_le_add_of_mem_rankTwoFullEllipses`, `disjoint_rankTwoFullEllipses_of_add_lt_sqrt_mul_abs_centerSeparation` | Shared curvature and aligned centers. A common point implies `sqrt(kappa)*abs(1-mu) <= a+b`; strict reverse inequality excludes it. Equality is not positive separation. Pure geometry permits arbitrary real `mu`. |
| Constructive common point and exact overlap test | `rankTwoFullEllipses_inter_nonempty_of_sqrt_mul_abs_centerSeparation_le_add`, `rankTwoFullEllipses_inter_nonempty_iff` | Intersect scale intervals and choose their maximum lower endpoint with zero shift. The full-plane witness still requires actual-domain membership. Zero radii are included. |
| Reduced real-loss intersection | `rankTwoLossAdmissibleSets_inter_nonempty_iff` | Additionally bounded correlation, nonnegative real budgets and budget squared at least the floor. Matrix/sorted-target correspondence is a separate earlier premise, not supplied by the scalar geometry. |
| Full Euclidean distance, lower bound and attaining pair | `rankTwoFullEllipseDistance`, `rankTwoFullEllipseDistance_le_dist_of_mem`, `exists_rankTwoFullEllipseDistance_eq_dist` | `max(0, abs(1-mu)-(a+b)/sqrt(kappa))`; lower bound uses scale-coordinate distance, attainment uses a common point or facing axial boundaries. The disk-coordinate transformation is not a general Euclidean isometry. |
| Real nonempty-set distance equalities | `rankTwoFullEllipse_admissibleSetDist_eq`, `rankTwoLossAdmissibleSetDist_eq` | Source interfaces explicitly retain witnesses that both sets are nonempty. Loss-derived specialization retains the correlation, budget and radicand hypotheses. No finite distance is assigned to empty clipped sets. |
| Declared rectangle and restrictions | `rankTwoCandidateRectangle`, `rankTwoSpectralEllipseInRectangle`, `rankTwoOperatorEllipseInRectangle` | Coordinatewise closed interval and set intersections, not an open-positive-scale optimizer. Ordered finite endpoints define the nonempty box used in the exposition; enforcing `q>0` by a closed box needs strictly positive lower scale. |
| Restriction unchanged under containment | `rankTwoSpectralEllipseInRectangle_eq_full_of_subset`, `rankTwoOperatorEllipseInRectangle_eq_full_of_subset` | Explicit full-set containment, not merely feasible centers or nonempty clipped sets. The manuscript derives exact axis-extents as hand criteria for this premise. |
| Rectangle overlap/distance formulas | `rankTwoEllipsesInRectangle_inter_nonempty_iff`, `rankTwoEllipsesInRectangle_admissibleSetDist_eq` | Both full ellipses must be contained in the declared rectangle. The distance theorem additionally retains nonempty-set witnesses. No theorem here computes arbitrary clipped-ellipse distance. |

This increment maps **nineteen remaining public declarations: six definitions
and thirteen theorems**, with no additional private helpers in this slice.
Together with the earlier twenty-declaration slice, this accounts for the
module's thirty-nine public declarations, not the whole geometry family.
The supporting definitions `admissibleSetEDist`, `admissibleSetDist` and compact
nonempty/disjoint-set statement
`exists_admissibleSetEDist_eq_edist_and_pos_of_compact` in
`Geometry/AdmissibleSets.lean` clarify distance representation and attainment;
that module as a whole is not newly audited here.

Closed-box coordinate clipping and its individual constrained minima, exact
axis-extent containment criteria, and the rational clipped-distance
counterexample are explicitly hand arguments. In that synthetic example the
full sets overlap but both nonempty clipped sets are separated by `1/10`;
`3/4` is the operator radius and `5/4` its real-loss budget. The example is not
material evidence or a selected campaign domain. Generic open restrictions
need their own attainment argument. One allowed-branch common witness proves
union compatibility; separation requires control of all branches.

No `Hilbert/AdmissibleBalls.lean` family-wide audit, general admissible-set
family completion, certificate checker/serializer review, runtime premise
authentication, source proof compilation, frozen PRF-05 admission or physical
validation follows from this bounded exposition. Historical source identities,
weights, allowed families and scientific gates remain unchanged.

## Generic admissible sets and inner-product balls

Sections `sec:admissible-metric-foundations` and `sec:admissible-hilbert-balls`
complete the bounded statement exposition of the two modules below under
`ProjectKoios/BandGauge/`. This later refinement addresses modules deferred by
the earlier tranches without enlarging those historical review scopes. It
includes previously inspected supporting declarations, not twenty-one newly
absent results. Source statements and premises were inspected; no fresh Lean
build, proof-body/trusted-base audit or executable certificate review is claimed.

| Manuscript treatment | Exact owning declarations | Premises and unmatched scope |
|---|---|---|
| Extended and finite real set distance | `Geometry/AdmissibleSets.lean`: `admissibleSetEDist`, `admissibleSetDist`, `admissibleSetEDist_ne_top_of_nonempty`, `ofReal_admissibleSetDist_eq_admissibleSetEDist` | A metric space with finite pointwise distances. Empty input gives extended value top, not a reported finite model distance. Nonempty input witnesses make the extended value finite and qualify real conversion. These proof interfaces do not implement runtime nonemptiness authentication. |
| Feasible pair, common point and positive lower bound | `Geometry/AdmissibleSets.lean`: `admissibleSetEDist_le_edist_of_mem`, `admissibleSetEDist_eq_zero_of_mem_inter`, `disjoint_of_pos_le_admissibleSetEDist` | Membership and metric infimum algebra; no compactness assumption. A feasible pair is only an upper bound; a common point proves zero; a valid strictly positive lower bound excludes every common point. |
| Generic loss sublevels and joint-admissibility implications | `Geometry/AdmissibleSets.lean`: `spectralAdmissibleSet`, `alignedOperatorAdmissibleSet`, `admissibleSetEDist_eq_zero_of_loss_bounds`, `not_exists_jointly_admissible_of_pos_le_admissibleSetEDist` | Source functions and budgets are real-valued, without an intrinsic nonnegative-loss hypothesis. Physical loss nonnegativity is separate; negative budgets imply emptiness only when the chosen loss is nonnegative. Both inequalities must hold at one candidate. |
| Compact nonempty attainment and exact dichotomy | `Geometry/AdmissibleSets.lean`: `exists_admissibleSetEDist_eq_edist_and_pos_of_compact`, `exists_admissibleSetEDist_eq_edist_of_compact`, `admissibleSetEDist_eq_zero_iff_inter_nonempty_of_compact`, `admissibleSetEDist_pos_iff_disjoint_of_compact` | Both sets compact and nonempty. Attainment does not require disjointness; positivity does. Neither closedness alone nor numerical proximity supplies these exact converses. Existence is not an executable minimization algorithm. |
| Closed balls and candidate center gap | `Hilbert/AdmissibleBalls.lean`: `hilbertAdmissibleBall`, `hilbertBallDistance` | Normed real inner-product-space signature, not necessarily complete or finite-dimensional. A negative radius gives an empty ball; the algebraic center-gap expression alone remains defined but is then not a nonempty-set distance. |
| Ball overlap and pairwise lower bound | `Hilbert/AdmissibleBalls.lean`: `hilbertAdmissibleBalls_inter_nonempty_iff`, `hilbertBallDistance_le_dist_of_mem` | Overlap iff needs nonnegative radii and affine interpolation. The source lower-bound theorem omits the inner-product instance and needs only point memberships; its argument is metric geometry. The converse overlap test does not hold for arbitrary metric spaces. |
| Attaining pair and real ball-distance formula | `Hilbert/AdmissibleBalls.lean`: `exists_hilbertBallDistance_eq_dist`, `hilbertAdmissibleBall_admissibleSetDist_eq` | Nonnegative radii give nonempty balls. A common point or facing affine boundary points attain `max(0,D-r1-r2)`; no compactness of infinite-dimensional balls is presumed. Coincident centers avoid division by zero; zero radii and contact remain valid. |

The two complete source modules contain **twenty-one public declarations: six
definitions and fifteen theorems**, with no private supporting declarations
in these modules. This is not completion of the full Hilbert/geometry families.
The closed-disjoint noncompact zero-distance example and two-point metric-ball
counterexample are explicit hand illustrations, not additional mechanized
statements or material data.

Finite weighted Frobenius fields need a declared real vector space, positive
weights and energy normalization before the correlation and square-root power
can instantiate an inner product and norm. Zero-weight seminorms do not supply
a metric on raw fields. No quotient, discarded direction or operator-norm
identification is introduced. Ambient ball overlap does not establish a model
witness without a feasible preimage under a common loss-representation map;
residual distance is not parameter distance without a separate metric bridge.
The source modules do not authenticate those runtime/model correspondences.

The earlier approximate-equality wording is tightened: equal exact lower/upper
bounds identify an exact distance; close numerical estimates do not establish
exact equality or literal intersection. Enclosure and resolution meanings stay
separate. No threshold, allowed family, weight, physical assumption, historical
binding, frozen PRF-05 status or certificate checker is changed. Remaining
certificate/serializer contracts, broad exhaustive coverage and scientific
validation are still open.

## Exact rational separation-certificate statement refinement

Section `sec:admissible-rational-separation-checks` treats the three selected
modules under `ProjectKoios/BandGauge/Certificates/`. Their explicit public
source declarations are listed below. Source statements, conditions and map
directions were inspected; no new Lean compilation, checker execution,
proof-body audit or authenticated runtime correspondence is claimed.

| Owning module | Data, predicate and Boolean decision | Real parameter encoding |
|---|---|---|
| `RankTwoSeparation.lean` | `RankTwoSeparationCertificate`, `RankTwoSeparationCertificate.Valid`, `rankTwoSeparationCertificateConditions`, `checkRankTwoSeparationCertificate` | `rankTwoParameterOfRat`, `RankTwoSeparationCertificate.candidateRectangle`, `RankTwoSeparationCertificate.spectralWitness` |
| `RankTwoSeparationEnclosure.lean` | `RankTwoSeparationEnclosureCertificate`, `RankTwoSeparationEnclosureCertificate.Valid`, `rankTwoSeparationEnclosureCertificateConditions`, `checkRankTwoSeparationEnclosureCertificate` | `RankTwoSeparationEnclosureCertificate.candidateRectangle`, `RankTwoSeparationEnclosureCertificate.spectralWitness` |
| `RankTwoSeparationBox.lean` | `RankTwoSeparationBoxCertificate`, `RankTwoSeparationBoxCertificate.Valid`, `rankTwoSeparationBoxCertificateConditions`, `checkRankTwoSeparationBoxCertificate` | `RankTwoSeparationBoxCertificate.candidateRectangle`, `RankTwoSeparationBoxCertificate.spectralWitness` |

Each module additionally declares one anonymous `Decidable` instance for its
conditions. The Boolean is `decide` applied to that exact rational conjunction;
validity records are propositions, not evidence-acquisition objects. Rational
shift/scale coordinates embed in the real Euclidean parameter plane, with
coordinate 0 shift and coordinate 1 scale. `LambdaRadiusUpper` fields bound the
scale half-width, not energy eigenvalues.

| Mathematical implication | Exact owning theorems | Premises and limits |
|---|---|---|
| Boolean true recovers rational validity | Point: `valid_of_checkRankTwoSeparationCertificate_eq_true`; enclosure: `valid_of_checkRankTwoSeparationEnclosureCertificate_eq_true`; box: `valid_of_checkRankTwoSeparationBoxCertificate_eq_true` | Exact conjunction and rational decision, followed by structured proof recovery. Not runtime parsing, provenance authentication or a theorem that rejection implies overlap. |
| Encoded spectral point | Point: `spectralWitness_mem_of_check_eq_true`; enclosure: `enclosureSpectralWitness_mem_of_check_eq_true`; box: `boxSpectralWitness_mem_of_check_eq_true` | Positive-scale point in the spectral ellipse and encoded candidate rectangle. This is not a common spectral/operator witness. The box theorem requires the independently supplied real curvature to lie in its bounds; the point is uniform over those curvatures. |
| Both full ellipses contained in the candidate rectangle | Point: `fullEllipses_subset_candidateRectangle_of_check_eq_true`; enclosure: `fullEllipses_subset_enclosureCandidateRectangle_of_check_eq_true`; box: `fullEllipses_subset_boxCandidateRectangle_of_check_eq_true` | Nonnegative radius/scale-width bounds, real operator radicand, rational extents and strictly positive lower scale for the whole rectangle. Enclosure/box conclusions additionally require the actual real center/pair to lie in supplied rational bounds. |
| Strict full-ellipse disjointness | Point: `disjoint_fullEllipses_of_check_eq_true`; enclosure: `disjoint_fullEllipses_of_enclosureCheck_eq_true`; box: `disjoint_fullEllipses_of_boxCheck_eq_true` | Squared strict comparison plus sign premises imply the unsquared geometric gap. Enclosure variants restrict centers to `[muLower,muUpper]` inside `[0,1]`; joint bounds require `0<kappaLower<=kappaUpper`. No distance value or application-resolution comparison is returned. |
| Exact algebraic-center enclosure | `RankTwoSeparationEnclosure.lean`: `sevenTenths_lt_inv_sqrtTwo_lt_seventyOneHundredths` | `7/10 < 1/sqrt(2) < 71/100`, proved by positive squaring and rational arithmetic. It does not identify or authenticate a calculated/material correlation. |

The three modules contain **32 explicitly named public declarations: six
structures, thirteen definitions and thirteen theorems**, plus **three
anonymous decidability instances** (35 explicit declaration sites total).
There are no private supporting declarations in these modules. Generated
structure projections and derived `DecidableEq`/`Repr` machinery are not extra
hand-enumerated mathematical results. This is not whole certificate-family,
trusted-base or executable-deployment completion.

The uncertainty box in `(kappa,mu)` differs from the candidate rectangle in
`(s,q)`. The former is deterministic, not a statistical independence model.
Upper curvature/lower center control maximum floor; lower curvature/upper
center control maximum radicand, scale widths and minimum separation; upper
curvature controls the encoded spectral witness. The fixed-curvature enclosure
case specializes the same bounds. Endpoint monotonicity requires the checked
nonnegative center interval and cannot be reused blindly for signed intervals.
The actual real quantities' membership in the supplied enclosure remains an
external premise, not a result of these checkers.

The rational worked inputs are synthetic hand examples satisfying sufficient
inequalities, not reports of executed Lean checks or retained scientific runs.
The strictly positive uniform original-coordinate distance lower bound `g_K`
is explicitly a hand corollary using the previously reviewed distance formula,
not another named checker API. Squared slack is not parameter distance. A
positive distance bound must separately exceed the declared resolution; a
failed conservative certificate or an insufficient resolution bound remains
uncertified by that route, not proof of compatibility. Every allowed alignment
branch still needs control for a global separation claim.

No certificate implementation, serializer, schema, runtime consumer, threshold,
weight, model family, physical assumption, historical source binding or frozen
PRF-05 status is changed. Source/build identity, exact decoding, acquisition of
valid enclosures, matrix/spectral correspondence, runtime authentication,
scientific validation and broader coverage remain open obligations.

## Alignment-family hierarchy and conditional strictness

Section `sec:admissible-alignment-family-hierarchy` treats all explicit public
statements in `ProjectKoios/BandGauge/Alignment/Family.lean` and
`FamilySeparation.lean`. These are abstract decision spaces, not necessarily
finite families and not runtime optimizers. Statements and hypotheses were
inspected; no fresh Lean compilation or proof-body/trusted-base audit is claimed.

| Manuscript treatment | Exact owning declarations | Premises and unmatched scope |
|---|---|---|
| Fields, families and constant maps | `Family.lean`: `AlignmentField`, `AlignmentFamily`, `constantAlignmentField`, `singletonAlignmentFamily`, `globalAlignmentFamily`, `completeAlignmentFamily` | Fixed complex inner-product reference/candidate representatives. A field maps each point to a surjective complex-linear isometric equivalence from reference to candidate. Global means constant in these representatives; complete means all fields of this type, without implied continuity/sewing/covariance. An arbitrary singleton need not be global. |
| Acceptance, identity and unconditional inclusions | `Family.lean`: `AlignmentFeasible`, `identityAlignmentField`, `identityAlignmentFamily`, `constantAlignmentField_mem_globalAlignmentFamily`, `identityAlignmentField_mem_globalAlignmentFamily`, `identityAlignmentFamily_subset_globalAlignmentFamily`, `globalAlignmentFamily_subset_completeAlignmentFamily` | Identity requires one already identified space. Feasibility is existential acceptance of a whole field under a supplied proposition. Inclusions are not automatically strict; global membership needs a supplied constant isometry. No nonempty family or physical identification is inferred by notation alone. |
| Feasibility transfer and characterizations | `Family.lean`: `AlignmentFeasible.mono`, `alignmentFeasible_singleton_iff`, `alignmentFeasible_identity_iff`, `alignmentFeasible_global_iff`, `alignmentFeasible_complete_iff` | Same acceptance predicate and proved subset. Feasibility transfers small to large; infeasibility transfers large to small. Singleton/identity test their sole field; global quantifies one constant isometry; complete quantifies an arbitrary field. No pointwise/whole-field acceptance quantifier exchange or attainment result is supplied. |
| Selected-point fields and evaluation | `FamilySeparation.lean`: `twoPointAlignmentField`, `twoPointAlignmentField_selected`, `twoPointAlignmentField_other`, `twoPointAlignmentField_not_mem_globalAlignmentFamily`, `twoPointAlignmentField_mem_completeAlignmentFamily` | Decidable equality for the piecewise definition. Nonconstant conclusion additionally needs distinct points and distinct supplied unitary values. Complete membership alone supplies no physical admissibility or cross-point regularity. |
| Proper identity/global and global/complete inclusions | `FamilySeparation.lean`: `constantAlignmentField_not_mem_identityAlignmentFamily`, `identityAlignmentFamily_ssubset_globalAlignmentFamily`, `globalAlignmentFamily_ssubset_completeAlignmentFamily` | Identity/global strictness needs nonempty point domain and supplied nonidentity unitary. Global/complete strictness needs two distinct points, distinct isometries and decidable point equality. Empty/singleton domains do not justify unconditional strictness. |
| Counterexamples to reverse feasibility transfer | `FamilySeparation.lean`: `exists_alignmentFeasible_larger_not_smaller_of_ssubset`, `exists_globalFeasible_not_identityFeasible`, `exists_completeFeasible_not_globalFeasible` | Choose an excluded larger-family field and the predicate of exact equality with it. The theorem establishes existence of a separating predicate, not strict improvement for every loss, a frozen physical loss or a runtime optimization result. |

The two modules contain **29 named public declarations: two abbreviations,
eight definitions and nineteen theorems**, with no private supporting or
anonymous instance declarations. The hand loss-infimum and parameter-set
separation monotonicity corollaries are explicitly not additional declarations
in these modules. Empty alignment families have no feasibility witness;
minimization needs nonemptiness in addition to the stated finite or compact-
continuous attainment premises. An infimum boundary is not an attained witness.

Source/candidate map direction and operator pushforward/pullback are made
explicit before use, without silently identifying a right-acting basis matrix
with a reference-to-candidate map. Empty-domain coincidence of the three
common-space families, one-point global/complete coincidence, and the `I2/-I2`
illustration are hand observations. The two matrices are distinct unitary maps
but have the same conjugation action; strict family inclusion need not improve
a specified operator loss. No quotient by phases/stabilizers is introduced.

A pointwise family is a mathematical relaxation only after actual subset
inclusion and unchanged losses/metric/state contracts are established. A
witness in the relaxed family does not automatically lie in a restricted
physical family; a separation proved for a smaller list does not decide the
larger one. No campaign family, allowed transformation, threshold, physical
assumption, historical binding, frozen PRF-05 status or runtime API is changed.
Broader family coverage, optimizer/attainment contracts, runtime authentication
and scientific validation remain separate obligations.

## Finite compatibility and alignment attainment

Section `sec:admissible-finite-compatibility` treats the two selected modules
under `ProjectKoios/BandGauge/Decision/`. In the table, unqualified names other
than the top-level `FiniteCompatibilitySchema` belong to that schema's
namespace. Statements/conditions were inspected, not freshly compiled or
executed. These abstract carriers and predicates are not runtime data admission.

| Manuscript treatment | Exact owning declarations | Premises and unmatched scope |
|---|---|---|
| Inventories, channels, loss and witnesses | `FiniteCompatibility.lean`: `FiniteCompatibilitySchema`, `AlignmentChannelsAccept`, `AttainsAlignedOperatorLoss`, `alignedOperatorLossInfimum`, `AlignedOperatorInfimumPasses`, `ConformantOperatorWitness` | Finite model/candidate/channel inventories; alignment families are arbitrary sets and may depend on model and candidate. Losses/budgets are extended nonnegative values, possibly top. One conformant witness uses the same candidate/alignment for the budget and all channel predicates; minimization is separate. |
| Central and witness acceptance/compatibility | `FiniteCompatibility.lean`: `SpectralAccepts`, `OperatorAccepts`, `OperatorWitnessAccepts`, `spectralAdmissibleCandidates`, `operatorAdmissibleCandidates`, `Compatible`, `WitnessCompatible`, `compatible_iff_exists_common_candidate`, `witnessCompatible_iff_exists_common_witness`, `compatible_of_witnessCompatible` | Candidate-inventory membership in each acceptance predicate; central operator acceptance explicitly retains family nonemptiness and infimum passage. A common candidate is required. Witness compatibility additionally requires one alignment satisfying every channel. The generic reverse implication is not supplied. |
| Infimum and attaining/budget alignments | `FiniteCompatibility.lean`: `alignedOperatorLossInfimum_le_of_mem`, `alignedOperatorLossInfimum_eq_of_attains`, `alignedOperatorInfimumPasses_of_exists`, `alignedOperatorInfimumPasses_iff_exists_of_attains`, `alignedOperatorInfimumPasses_of_operatorWitnessAccepts`, `operatorAccepts_of_operatorWitnessAccepts`, `operatorWitnessAccepts_of_operatorAccepts_of_attains` | Family member bounds the infimum from above; an actual minimizer identifies it. Budget existence follows back from infimum passage only with attainment. A supplied attaining alignment must separately satisfy channels before the stronger witness bridge. Neither a scalar minimum nor raw infimum passage proves channel conformance. |
| Central-set metric interface | `FiniteCompatibility.lean`: `compatibilityEDist`, `compatibilityEDist_eq_zero_of_compatible`, `not_compatible_of_pos_le_compatibilityEDist`, `spectralAdmissibleCandidates_finite`, `operatorAdmissibleCandidates_finite`, `exists_compatibilityEDist_eq_edist`, `compatibilityEDist_eq_zero_iff_compatible`, `compatibilityEDist_pos_iff_not_compatible` | Metric on candidate carrier. Finite accepted subsets are compact; exact attainment and zero/positive converses require both sets nonempty. Elementary common-point/positive-bound implications do not. Empty distance remains top, not a finite reported separation. These sets are central, not automatically channel-witness sets. |
| Conformant model transfer | `FiniteCompatibility.lean`: `ConformantModelEmbedding`, `compatible_of_conformantModelEmbedding`, `witnessCompatible_of_conformantModelEmbedding` | Injective candidate map, inventory membership, spectral passage, alignment nonemptiness, raw infimum passage and conformant-witness transfer are explicit contract fields. Larger witness may use a different alignment. Neither model-order labels nor “nested” establish these premises or metric preservation. |
| First-compatible semantics | `FiniteCompatibility.lean`: `IsFirstCompatible`, `exists_isFirstCompatible`, `isFirstCompatible_unique`, `isFirstCompatible_iff` | Relative to supplied finite model inventory and linear order; existence needs a compatible inventory member. Every earlier inventory member must fail, without pass/fail monotonicity. Uses central compatibility, not automatically the stronger witness predicate or all possible model classes. No runtime decision algorithm is authenticated. |
| Finite-family scalar attainment | `FiniteAlignmentAttainment.lean`: `exists_attainsAlignedOperatorLoss_of_finite`, `alignedOperatorInfimumPasses_iff_exists_of_finite`, `exists_budgetAlignment_of_operatorAccepts_of_finite` | Alignment set finite and nonempty; central operator acceptance supplies nonemptiness in the last theorem. Minimum exists in extended nonnegative order and may itself be top. Finiteness of candidate inventory alone does not make alignments finite. Mandatory channels are not inferred. |
| Finite-family channel bridge | `FiniteAlignmentAttainment.lean`: `AttainingAlignmentsAcceptChannels`, `operatorWitnessAccepts_of_operatorAccepts_of_finite`, `witnessCompatible_of_compatible_of_finite`, `compatible_iff_witnessCompatible_of_finite` | Every attaining alignment separately passes all mandatory channels: a sufficient, not necessary, condition. Model-level equivalence quantifies finiteness and that channel condition over candidate-inventory members; nonemptiness for the actually used candidate comes from central acceptance. Witness-to-central direction does not need finiteness. |

The two modules contain **45 named public declarations: two structures,
fifteen definitions and twenty-eight theorems**, with no private helper or
anonymous-instance declarations. Supporting `OperatorChannels.lean` interfaces
and imported `FiniteCutoff.lean` first-passing semantics were read as
dependencies, not newly audited as whole modules in this increment.

Hand examples distinguish an unattained zero infimum on an infinite alignment
family, scalar-minimizing versus channel-conformant alignments, and
`forall channel, exists alignment` versus `exists alignment, forall channel`.
The earlier “complete witness” wording now requires a budget/channel-feasible
alignment, not necessarily an argmin. Empty channel inventories are vacuous,
not proof of external coverage; top-valued generic losses/budgets do not waive
campaign finiteness policies. First-compatible existence does not select a
scientific successor, and central zero separation does not manufacture a
mandatory-channel witness. No physical loss, inventory, allowed alignment
family, threshold, historical source binding or frozen PRF-05 status changes.
Statement correspondence for [channel budgets](#mandatory-channels-and-four-stage-budget-synthesis),
[channel composition](#mandatory-channel-composition-and-extended-residual-witnesses),
and [concrete aligned-operator budgets](#concrete-finite-aligned-operator-loss-and-stability-budgets)
is treated below. Runtime data/decision authentication, actual channel coverage,
continuous model coverage, proof-body/trusted-base completeness and scientific
validation remain open obligations.

## Mandatory channels and four-stage budget synthesis

Section `sec:admissible-channel-budgets` maps the three selected modules under
`ProjectKoios/BandGauge/Decision/`. Correspondence is at statement/exposition
level, with no fresh Lean compilation or proof-body/trusted-base audit.

| Manuscript treatment | Exact owning declarations | Premises and unmatched scope |
|---|---|---|
| Tagged errors versus structural propositions | `OperatorChannels.lean`: `MandatoryOperatorChannel`, `FiniteMandatoryOperatorChannelData`, `ErrorChannelsAccept`, `StructuralRequirementsAccept`, `Accepts` | Finite model-indexed inventories. Exact extended-nonnegative error values depend on model/candidate/alignment; budgets depend on model/channel. Structural requirements are arbitrary propositions, not numeric penalties or executable Booleans. One common tuple; empty inventories are vacuous. |
| Disjoint tagged inventory and predicate equivalence | `OperatorChannels.lean`: `channelInventory`, `channelPasses`, `channelPasses_error`, `channelPasses_structural`, `accepts_iff_tagged_channels` | Left tags mean precisely the error inequality; right tags retain the supplied proposition. Identically printed identifiers in different branches are distinct. Finite enumeration does not decide structural propositions or establish external coverage. |
| Generic-channel replacement | `OperatorChannels.lean`: `withMandatoryOperatorChannels`, `withMandatoryOperatorChannels_alignmentChannelsAccept_iff` | Replaces only the channel inventory/predicate and preserves all other schema fields. Does not append old channels, prove their preservation, or infer conformance from central scalar loss. |
| Named fields and finite-maximum adapter | `FourStageResidualChannels.lean`: `FourStageResidualErrorChannel`, `fourStageResidualField`, `fourStageMaximumErrorValue`, `maximumFourStageResidualChannelData` | Four constructors, one explicit anonymous `Fintype` instance and derived `DecidableEq`; finite evaluation type and normed additive commutative codomain. Four fields, three increments, four finite-maximum errors. Structural carrier/inventory empty; no general consumer ledger completeness. |
| Triangle, inventory and exact four-channel acceptance | `FourStageResidualChannels.lean`: `fourStageMaximumErrorValue_total_le`, `maximumFourStageResidualChannelData_errorInventory`, `maximumFourStageResidualChannelData_accepts_iff` | Field telescoping gives a scalar triangle bound, not equality or root-sum-square addition. All four channels required without a further premise; empty evaluation has zero summaries but is not scientific admission. No implicit RMS, Frobenius or matrix operator-norm identification. |
| Budget monotonicity | `FourStageResidualChannels.lean`: `maximumFourStageResidualChannelData_accepts_mono_budget` | Every upper budget increases, with fields and common tuple unchanged. Logical implication, not permission to change a frozen threshold. |
| Exact budget records and selector | `FourStageResidualBudgetSynthesis.lean`: `FourStageResidualBudget`, `componentSum`, `HasTotalHeadroom`, `channelBudget`, `fourStageResidualBudgetFunction` | Model-wise record of four extended-nonnegative budgets; component sum bounded by total is an explicit sufficient premise, not inferred runtime headroom or residual-scalar additivity. Zero/infinite mathematical budgets do not waive campaign positivity/finite-value requirements. |
| Components imply total only with headroom | `FourStageResidualBudgetSynthesis.lean`: `fourStageMaximumErrorValue_total_le_budget_of_components`, `maximumFourStageResidualChannelData_budget_accepts_iff`, `maximumFourStageResidualChannelData_budget_accepts_iff_components` | Three component inequalities plus total headroom imply total passage for the same fields. Four-channel equivalence needs no headroom; reduction to three does. Headroom not necessary for individual acceptance; total alone does not imply component passage. |
| Adapted alignment-channel semantics | `FourStageResidualBudgetSynthesis.lean`: `withFourStageMaximumResidualChannels`, `withFourStageMaximumResidualChannels_alignmentChannelsAccept_iff`, `withFourStageMaximumResidualChannels_alignmentChannelsAccept_iff_components` | Generic channels replaced by the narrow adapter. Four inequalities always; three iff explicit headroom. Original inventories/families/losses/central budgets unchanged; previous or structural channels absent from replacement are not retained automatically. |
| Same-witness compatibility bridges | `FourStageResidualBudgetSynthesis.lean`: `withFourStageMaximumResidualChannels_conformantOperatorWitness_iff_components`, `withFourStageMaximumResidualChannels_operatorWitnessAccepts_iff_components`, `withFourStageMaximumResidualChannels_witnessCompatible_iff_components` | Model-wise headroom. Family membership and central operator budget remain; operator-witness acceptance additionally retains candidate membership/existence; witness compatibility retains the same candidate's spectral passage. No minimization or independent alignments per component. Total residual budget is not identified with the unchanged central operator budget. |

This accounts for **34 explicitly named public declarations: one abbreviation,
two structures, one inductive type, fourteen definitions and sixteen theorems**,
plus one explicit anonymous `Fintype` instance. Compiler-generated declarations
from deriving/structures/inductives are not claimed as an independently audited
inventory. `Hilbert/FourStageResidualChannels.lean` and generic finite compatibility
remain supporting already-treated dependencies, not new proof-body audits.

Hand/synthetic controls distinguish missing headroom, sufficient but unnecessary
headroom, cancellation, distinct sample peaks, tagged-name collisions, vacuous
inventories, finite/infinite order boundaries, and common versus separate
channel witnesses. Exact rational/finite controls are not maintained checker,
optimizer, stage-producer or material execution. Mathematical redundancy does
not authorize removing a runtime total check. The broader error ledger, source
artifacts, norms/units and stage correspondences still need application-owned
authentication. Channel composition is treated separately below;
concrete aligned-operator budgets are treated in their own section below.
Runtime correspondence, scientific acceptance and the repository-wide coverage
finding remain open. Frozen PRF-05 status and all
campaign contracts are unchanged.

## Mandatory-channel composition and extended residual witnesses

Section `sec:admissible-channel-composition` maps the complete explicit named
public statement surface of `ProjectKoios/BandGauge/Decision/MandatoryChannelComposition.lean`.
It contains **17 declarations: three definitions and fourteen theorems**;
there are no explicit anonymous instances or private helper declarations.
Compiler-generated auxiliaries and proof bodies are not independently audited.

| Manuscript treatment | Exact owning declarations | Premises and unmatched scope |
|---|---|---|
| Precise-data composition and inventories | `FiniteMandatoryOperatorChannelData.combine`, `combine_errorChannelInventory`, `combine_structuralRequirementInventory` | Independent left/right sum tags for errors and structural requirements. Original values, per-channel budgets and propositions are copied, not added, pooled, deduplicated or converted. Same model/candidate/alignment carriers, with finite model-indexed inventories. |
| Common-tuple conjunction | `combine_errorChannelsAccept_iff`, `combine_structuralRequirementsAccept_iff`, `combine_accepts_iff` | Universal predicates over disjoint sums split into conjunctions at one common tuple. Empty inventories remain vacuous; identifiers on opposite sides stay distinct. No external completeness or state-space alignment follows. |
| Generic-schema channel and conformant-witness bridges | `FiniteCompatibilitySchema.withCombinedMandatoryOperatorChannels_alignmentChannelsAccept_iff`, `withCombinedMandatoryOperatorChannels_conformantOperatorWitness_iff` | Adapt once with the combined precise dataset. Alignment-channel passage is conjunction; conformant witness additionally retains original family membership and central operator budget. Two sequential replacement adapters do not compose channels. Arbitrary old generic predicates are not automatically preserved. |
| Generic existential-witness bridges | `withCombinedMandatoryOperatorChannels_operatorWitnessAccepts_iff`, `withCombinedMandatoryOperatorChannels_witnessCompatible_iff` | Candidate-inventory membership and one common family alignment remain explicit. Witness compatibility retains unchanged spectral passage for the same candidate. Separate left/right candidate or alignment witnesses cannot be combined by distributing existential quantifiers. |
| Four-stage specialization and schema adapter | `extendedFourStageMaximumResidualChannelData`, `FiniteCompatibilitySchema.withExtendedFourStageMaximumResidualChannels` | Combine the narrow four-stage finite-maximum dataset with supplied extra precise data. Error carrier is residual-channel plus extra-error sum; structural carrier is empty-type plus extra-requirement sum. Outer error/structural tags remain separate from inner origin tags. Original schema inventories/families/losses/central budgets unchanged. |
| Four checks always; three under headroom, with all extras retained | `extendedFourStageMaximumResidualChannelData_accepts_iff`, `extendedFourStageMaximumResidualChannelData_accepts_iff_components` | Without headroom: four-stage acceptance and all extra errors/structural requirements. With headroom at the selected model: three component inequalities and all extras. Headroom does not establish extra conformance or waive finite-value/norm/unit contracts. |
| Extended alignment, conformant witness and compatibility | `FiniteCompatibilitySchema.withExtendedFourStageMaximumResidualChannels_alignmentChannelsAccept_iff_components`, `withExtendedFourStageMaximumResidualChannels_conformantOperatorWitness_iff_components`, `withExtendedFourStageMaximumResidualChannels_witnessCompatible_iff_components` | Headroom for the selected model, not every unused model. Original central operator budget, family/candidate membership and same-candidate spectral passage remain. No separate extended operator-witness acceptance theorem is claimed from this module. |

The hand and synthetic finite controls distinguish origin/kind tag collisions,
original budget preservation, empty inputs, composition versus replacement,
separate versus common existential witnesses, extra structural and numeric
failures, and selected-model headroom. These are not maintained Lean/checker,
optimizer, source-producer or material executions. Existing channel/budget and
finite-compatibility modules are dependencies, not fresh whole-module or
proof-body audits in this increment. No channel acquisition, runtime data binding,
serialization, physical ledger coverage, budget relaxation, or admission change
is established. Concrete aligned-operator budgets are treated next; broader
repository-wide coverage, trusted-base, runtime and scientific obligations remain
open.

## Concrete finite aligned-operator loss and stability budgets

Section `sec:admissible-aligned-operator-budget` maps all **16 explicit named
public declarations** in `ProjectKoios/BandGauge/Decision/AlignedOperatorBudget.lean`:
three definitions, one structure and twelve theorems. There are no explicit
anonymous instances or private helpers. Generated auxiliaries and proof bodies
are not separately audited, and no Lean build is performed.

| Manuscript treatment | Exact owning declarations | Premises and unmatched scope |
|---|---|---|
| Concrete loss and perturbation radius | `finiteAlignedOperatorLoss`, `finiteAlignedOperatorPerturbation` | Finite evaluation type; bounded complex-linear operator fields on complex inner-product spaces. Reference-to-candidate exact isometric bijections give candidate pullback on reference space. Concrete quantities are finite, embedded into extended nonnegative values. No finite-dimensionality, completeness or self-adjointness premise is needed for these bounds. |
| Finite maximum and zero characterization | `finiteAlignedOperatorLoss_eq_sup`, `finiteAlignedOperatorLoss_eq_zero_iff` | Maximum of pointwise induced operator norms; empty maximum zero. Zero means equality to the pulled-back field, not bare matrix equality across different spaces or adequate evaluation coverage. No automatic Frobenius/RMS interpretation or physical admission. |
| Isometric norm preservation and crude bound | `norm_alignedOperatorField_eq_finite`, `finiteAlignedOperatorLoss_le` | Exact isometric bijective pullback preserves candidate field norm; loss is bounded by sum of field norms. Approximate unitaries, partial isometries, projections and nonorthonormal raw matrix norms require different contracts. |
| Common-alignment stability | `norm_alignedOperatorDifferenceField_sub_le_finite`, `finiteAlignedOperatorLoss_le_add_perturbation`, `finiteAlignedOperatorLoss_le_budget_of_stable` | Both input pairs use the identical alignment field and evaluation space. Change of aligned differences is bounded by sum of input-field changes; baseline loss plus this radius below budget implies passage. Sufficient, not necessary. Different alignment fields cannot be compared with zero input radius alone. Reverse one-sided bound is a hand swapped-input corollary, not a new source declaration. |
| Explicit alignment projection and schema adapter | `FiniteAlignedOperatorCompatibilityData`, `FiniteAlignedOperatorCompatibilityData.toFiniteCompatibilitySchema`, `toFiniteCompatibilitySchema_alignedOperatorLoss` | Reference field model-indexed; candidate field model/candidate-indexed. Alignment carrier may bundle extra data, with `alignmentField` depending only on that carrier element. Adapter preserves inventories/families/spectral data/central budgets/channel predicates and defines only the concrete operator loss. No hidden optimization, runtime parsing or normalization. |
| Concrete conformant and operator witnesses | `conformantOperatorWitness_of_finiteAlignedOperatorLoss`, `operatorWitnessAccepts_of_finiteAlignedOperatorLoss` | Same alignment-family member passes concrete operator budget and every mandatory channel. Candidate inventory membership is added for operator-witness acceptance. A small norm does not supply other premises; no minimizer is required. |
| Central and witness compatibility bridges | `operatorAccepts_of_finiteAlignedOperatorLoss`, `witnessCompatible_of_finiteAlignedOperatorLoss` | The selected central bridge passes through a conformant witness and retains all its channel premises; generic central acceptance remains weaker. Witness compatibility additionally requires the same candidate's supplied spectral budget. No optimizer/attainment, model-inventory membership or external completeness is inferred. |

The pointwise algebra/norm modules `Bloch/AlignedDifference.lean` and
`Bloch/AlignedDifferenceBounds.lean`, with `Decision/FiniteCompatibility.lean`,
are supporting dependencies only, not whole-module or proof-body audits newly
closed by this increment. Sewing covariance is not supplied by the concrete
compatibility record's bare operator/alignment fields. Exact map direction,
common-space identification, units, normalization, geometry and energy reference
remain application contracts.

Hand/synthetic controls show sufficient versus unnecessary stability headroom,
different-alignment failure with unchanged inputs, operator norm versus Frobenius
and RMS summaries, empty evaluation, mandatory-channel rejection, and a common
candidate/alignment for all witness obligations. Floating illustrations use an
explicit `1e-12` tolerance, not rigorous enclosures. Budget stability is not
source-build or physical uncertainty coverage. No native checker/optimizer/stage
execution, science validation, campaign setting or PRF-05 status changes. The
repository-wide coverage, trusted-base, runtime and scientific obligations remain
open.

## Finite Pareto, threshold/cost decisions and exact checks

Main-chapter sections `sec:admissible-finite-pareto` and
`sec:admissible-finite-pareto-checks` in `chapters/admissible-sets-and-certificates.tex`
expand the earlier real-error specialization to the selected source interfaces
under `ProjectKoios/BandGauge/`. The legacy `sec:auxiliary-finite-pareto` and
`sec:auxiliary-finite-pareto-checks` labels remain aliases at the new location.
`Decision/FinitePareto.lean` has 22 explicitly named public declarations and
`Certificates/FinitePareto.lean` has six: **28 total**, comprising one abbreviation,
ten definitions, one inductive type and sixteen theorems. No explicit anonymous
instances or private helpers occur. Generated auxiliaries and proof bodies are
not independently audited; no Lean build or source-checker execution is claimed.

| Manuscript treatment | Exact owning declarations | Premises and unmatched scope |
|---|---|---|
| Table, weak improvement, dominance and efficiency | `Decision/FinitePareto.lean`: `ObjectiveTable`, `WeaklyImproves`, `Dominates`, `ParetoEfficient`, `weaklyImproves_refl`, `weaklyImproves_trans`, `dominates_irrefl`, `dominates_trans`, `not_dominates_of_objectives_eq` | Smaller-is-better coordinatewise preorder; weak-all/strict-any dominance. No finite objective type is required for these propositions or order properties. Tied objective vectors do not dominate one another; no unique decision, physical order or normalized error sum is inferred. |
| Threshold predicates and feasibility transfer | `Decision/FinitePareto.lean`: `ThresholdFeasible`, `ThresholdsRelaxed`, `thresholdFeasible_of_weaklyImproves`, `thresholdFeasible_of_thresholdsRelaxed` | Fixed table/inventory and coordinatewise upper budgets. Weak improvement and threshold relaxation preserve feasibility under preorder transitivity. Definitions need only LE; these implications use a preorder. Logical monotonicity is not campaign threshold-change authority. |
| Finite efficient weak improvers and feasible-front equivalence | `Decision/FinitePareto.lean`: `exists_paretoEfficient_weaklyImproves`, `exists_paretoEfficient_thresholdFeasible`, `exists_thresholdFeasible_iff_exists_paretoEfficient_thresholdFeasible` | Finite decision type, preorder-valued objectives, possibly infinite or empty objective type. A supplied decision or feasible witness supplies nonemptiness where needed; empty inventory gives no witness. Preserves threshold existence, not arbitrary cost minimization or continuous-front completeness. |
| Feasible cost and attainment | `Decision/FinitePareto.lean`: `IsMinimumFeasibleCost`, `exists_minimumFeasibleCost` | Arbitrary supplied feasible predicate/cost function. Definition needs LE cost; existence uses finite decisions, nonempty feasible class and linearly ordered costs. No finite cost assigned to empty class, no uniqueness with ties, no least-cost guarantee for incomparable costs. |
| Cost under threshold relaxation | `Decision/FinitePareto.lean`: `minimumFeasibleCost_anti_of_relaxed` | Both minimizers supplied, preorder objective values and preorder costs. Does not require finite decision type or linear cost order once witnesses exist. Relaxed minimum cost cannot increase; need not decrease strictly. |
| Prioritized two-channel qualitative classification | `Decision/FinitePareto.lean`: `JointFeasibilityClass`, `JointFeasibilityClass.Holds`, `exists_jointFeasibilityClass_holds` | Five meanings: inventory empty; first channel empty; first nonempty/second empty; individually nonempty disjoint; jointly feasible. First-empty includes both-empty. Logical existence needs neither finite decisions nor executable predicates. No separately mechanized uniqueness or runtime classification claim. |
| Exact Boolean dominance and thresholds | `Certificates/FinitePareto.lean`: `checkDominates`, `checkDominates_eq_true_iff`, `checkThresholdFeasible`, `checkThresholdFeasible_eq_true_iff` | Finite enumerated objectives with decidable equality; linearly ordered values and source-declared decidable comparisons. Decision arguments need not have a finite type for these individual checks. True iff exact source proposition; no tolerance or interval-unresolved rule. |
| Exact nondominated mask | `Certificates/FinitePareto.lean`: `paretoEfficientMask`, `paretoEfficientMask_eq_true_iff` | Also finite enumerated decisions with decidable equality. Sound and complete for the supplied total exact table, not authenticated external inventory, scientific admission or runtime value acquisition. Empty objectives give no dominance and vacuous threshold acceptance; empty decisions give no mask entries. |

The positive-weight real scalarization argument, the cheap-but-error-dominated
counterexample, cost incomparability/uniqueness cautions and finite synthetic
controls are hand exposition, not additional source theorems or maintained
checker execution. Pareto threshold-existence equivalence does not justify
filtering an independently cost-ranked problem to its error-only front.
The physical real-error specialization's nonempty/positive/finite-value policies
are not waived by abstract empty/infinite/order generality. No values, weights,
thresholds, source bindings, PRF-05 status or scientific gates change.
`Certificates/IntervalDecision.lean` and `Decision/FiniteCutoff.lean` retain their
earlier bounded exposition and are not newly whole-module audited here. Broader
coverage, proof-body/trusted-base completeness, runtime/data authentication and
scientific validation remain open.

## Acceptance gates for manuscript claims

A new calculation may enter the monograph as a calculated numerical-verification result
only when:

- its protocol and input precede confirmatory evaluation;
- its result was produced through maintained library APIs;
- its decisive quantities are independently reconstructed without importing the
  producer;
- training, guard, and withheld roles remain separate;
- state-space, basis, gauge, units, geometry, and energy reference are explicit;
- global losses are accompanied by block/shell and omitted-tail diagnostics where
  applicable;
- every figure is a deterministic view of retained result data;
- the software revision and dirty state are recorded;
- the package SHA-256 manifest passes; and
- the manuscript states the bounded conclusion and limitations.

Passing these gates establishes controlled software and numerical behavior only. It
does not establish material validity, uncertainty quantification, publication status,
or authority for protected external calculation.
