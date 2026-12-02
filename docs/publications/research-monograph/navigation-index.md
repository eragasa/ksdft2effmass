# Monograph navigation index

## Purpose and authority

This file is a source-navigation aid for humans and software agents. It does not
replace the table of contents, the back-of-book index, or the authoritative
scientific and computational records. Chapter and appendix prose remains
explanatory; applicable versioned files under `specification/`, computational
documentation, proof packages, and retained provenance records continue to own
their respective contracts and evidence.

The **Primary source** column identifies the manuscript location that owns the
main exposition. **Supporting sources** provide derivations, examples, or later
applications without redefining the primary discussion.

## Part I computational prerequisite sequence

1. `chapters/computational-quantities.tex` — quantities, units, coordinates,
   indexing, and metadata;
2. `chapters/finite-representations.tex` — vectors, bases, matrices, and finite
   representation contracts;
3. `chapters/hermitian-eigensystems.tex` — Hermitian spectral theory,
   characteristic equations, degeneracy, projectors, and eigensystem
   diagnostics;
4. `chapters/quantum-states-and-operators.tex` — quantum states, operators,
   Hamiltonians, and the one-dimensional particle in a box;
5. `chapters/particle-in-a-box-higher-dimensions.tex` — two- and
   three-dimensional boxes, tensor-product bases, Kronecker products, and
   sparse Kronecker sums;
6. `chapters/periodic-geometry.tex` — direct and reciprocal periodic geometry;
7. `chapters/bloch-periodic-finite-differences.tex` — Bloch seams and sparse
   finite-difference representations;
8. `chapters/projection-and-retained-spaces.tex` — projection, exact retained
   operators, frame-identity hypotheses, mixed-norm compression stability, leakage and ordered spectral
   bounds, eliminated-space downfolding, and projection-induced loss of exact
   finite range;
9. `chapters/symmetry-actions-and-represented-subspaces.tex` — metric-aware
   actions, retained-subspace closure, covariance, intertwiners, isotypic
   projectors and the conditional sector-multiplicity rank bound;
10. `chapters/sewing-maps-and-periodic-fibers.tex` — periodic-fiber identity,
    basis embedding, Bloch conventions, seven distinct sewing problems, projected
    sewing, reciprocal loops, and sewn-loop covariance;
11. `chapters/isolated-band-fourier-reduction.tex` — one-dimensional Bloch
    fibers, isolated scalar bands, complete hopping transforms, finite-range
    truncation, direct fitting, and withheld evaluation;
12. `chapters/composite-band-gauge-alignment.tex` — composite Bloch frames, the
    Bloch--Wannier bridge, polar transport, reciprocal closure, Procrustes
    alignment, arbitrary-rank known-gauge contracts, block hoppings, and gauge-dependent locality; and
13. `chapters/verification-and-evidence-vocabulary.tex` — bounded claims,
    verification, validation, uncertainty, and negative evidence.

## Part II model-adequacy sequence

1. `chapters/model-adequacy.tex` — the scientific motivation and distinction
   between exact retention and model-class approximation;
2. `chapters/operator-comparison.tex` — common-space identification, gauge,
   energy reference, represented differences, finite residual-channel
   decompositions, maximum/RMS triangle bounds, and the deliberate-truncation
   Fourier-tail boundary;
3. `chapters/admissible-sets-and-certificates.tex` — rank-two Pauli coordinates,
   ordered-band perturbation, exact alignment-family inclusion/strictness and
   feasibility directions, restricted harmonic alignment, finite-inventory central
   versus common-channel witness compatibility and conditional attainment,
   tagged mandatory error/structural channels and four-stage total-budget headroom,
   disjoint channel composition and extended same-witness residual requirements,
   concrete finite operator-norm losses and fixed-alignment perturbation budgets,
   finite Pareto feasibility, independent cost selection and exact finite checks,
   weighted normalized
   spectral and operator losses, correlation/curvature and budget premises,
   full-ellipse overlap and original-coordinate distance, qualified rectangle
   restriction and individual constrained minima, extended/nonempty set distances,
   compact attainment, ambient inner-product balls and model-preimage limits,
   exact rational separation predicates, supplied uncertainty enclosures and
   checker-versus-runtime boundaries,
   references integrated with the corresponding
   fitting and expressivity concepts, constrained alignment families,
   admissible-set intersections, common witnesses, quadratic geometry, and
   separation certificates; and
4. `chapters/evidence-for-model-adequacy.tex` — program-specific verification,
   validation, provenance, uncertainty, and claim discipline.

## Concept map

| Concept | Primary source | Supporting sources | Role in the manuscript |
|---|---|---|---|
| Computational quantity and metadata | `chapters/computational-quantities.tex` (`ch:training-computational-quantities`) | `chapters/finite-representations.tex`; `chapters/operator-comparison.tex` | Numbers, units, references, axis meanings, and operation-relative metadata |
| Fractional and Cartesian coordinates | `chapters/periodic-geometry.tex` (`ch:training-periodic-geometry`) | `chapters/computational-quantities.tex`; `chapters/bloch-periodic-finite-differences.tex` | Periodic coordinate map after general coordinate metadata |
| Vectors, bases, and matrices | `chapters/finite-representations.tex` (`ch:training-finite-representations`) | `chapters/quantum-states-and-operators.tex`; `chapters/operator-comparison.tex` | Finite coordinate representations |
| Ascending/decreasing ordered spectra and maximum/RMS errors | `chapters/hermitian-eigensystems.tex` (`sec:training-spectral-order-bridge`) | `chapters/mechanization-status.tex`; `chapters/computational-quantities.tex` | Explicit full-vector reversal with multiplicity; distinct Weyl and Hoffman--Wielandt normalizations, not runtime authentication |
| Finite compression stability and leakage | `chapters/projection-and-retained-spaces.tex` (`sec:training-compression-perturbation`) | `chapters/hermitian-eigensystems.tex`; `chapters/symmetry-actions-and-represented-subspaces.tex`; Appendix C | Exact-isometry frame versus ambient-projector bounds; reference-zero leakage; distinct maximum and retained-rank RMS spectral bounds, not numerical premise authentication |
| Exact frame hypotheses and known-gauge contracts | `chapters/projection-and-retained-spaces.tex` (`sec:training-exact-frame-identities`); `chapters/composite-band-gauge-alignment.tex` (`sec:training-exact-gauge-contracts`) | `chapters/symmetry-actions-and-represented-subspaces.tex`; `chapters/finite-dimensional-foundations.tex` | Unconditional frame identities versus exact isometry; right-action composition/recovery; convention metadata and bare metric equation versus qualified isometry; no frozen PRF-05 status change |
| Concrete aligned-operator losses and perturbation budgets | `chapters/admissible-sets-and-certificates.tex` (`sec:admissible-aligned-operator-budget`) | `chapters/operator-comparison.tex`; `sec:admissible-finite-compatibility`; `current-library-capability-crosswalk.md` | Exact reference-to-candidate pullback, finite maximum induced operator norm, common-alignment stability and sufficient budget headroom; explicit alignment-data projection; unchanged channel, membership and spectral witness obligations; no optimizer/runtime or material admission |
| Mandatory-channel composition and extended residual witnesses | `chapters/admissible-sets-and-certificates.tex` (`sec:admissible-channel-composition`) | `sec:admissible-channel-budgets`; `sec:admissible-finite-compatibility`; `current-library-capability-crosswalk.md` | Disjoint left/right origins and outer error/structural tags; conjunction at one candidate/alignment; compose precise data before schema replacement; explicit selected-model headroom derives total only, never waiving extra requirements or unchanged central/spectral obligations |
| Mandatory channels and four-stage budget headroom | `chapters/admissible-sets-and-certificates.tex` (`sec:admissible-channel-budgets`) | `chapters/operator-comparison.tex` (`sec:operator-finite-residual-channels`); `current-library-capability-crosswalk.md` | Same-witness exact inequalities and structural propositions; tagged replacement is not composition; all four finite-maximum channels versus three under explicit total headroom; central budgets remain distinct and unchanged |
| Finite residual channels and Fourier-tail boundaries | `chapters/operator-comparison.tex` (`sec:operator-finite-residual-channels`) | `chapters/isolated-band-fourier-reduction.tex`; `chapters/composite-band-gauge-alignment.tex` | Three-field/two-increment and four-stage identities; maximum/RMS triangle bounds, not scalar-error additivity; Parseval for deliberate truncation with distinct sample, rank, and energy normalizations |
| Weighted loss bridges and qualified quadratic sublevels | `chapters/admissible-sets-and-certificates.tex` (`sec:admissible-weighted-loss-bridge`; `sec:admissible-quadratic-premises`) | `chapters/operator-comparison.tex`; `chapters/hermitian-eigensystems.tex` | Normalized sample/rank/energy coefficients, correlation bound and reduced loss formulas; nonnegative budgets, zero curvature, radius radicands and unconstrained versus domain-constrained minima |
| Rank-two Pauli coordinates and harmonic loss geometry | `chapters/admissible-sets-and-certificates.tex` (`sec:admissible-rank-two-pauli`; `sec:admissible-rank-two-harmonic`) | `chapters/hermitian-eigensystems.tex`; `chapters/composite-band-gauge-alignment.tex` | Coordinate signs, ordered bands, Frobenius versus maximum/RMS bounds; doubled-angle real rotations and canonical harmonic optimum, not a full-unitary or runtime optimizer |
| Finite Pareto, thresholds, costs and exact Boolean checks | `chapters/admissible-sets-and-certificates.tex` (`sec:admissible-finite-decisions`; `sec:admissible-finite-pareto`; `sec:admissible-finite-pareto-checks`) | `sec:admissible-interval-cutoff`; `current-library-capability-crosswalk.md` | Weak-all/strict-any dominance; finite feasible-front equivalence versus independent cost minimization; ties and empty cases; supplied cost minimizers under relaxation; prioritized logical two-channel outcomes; finite exact-check interfaces, not runtime authentication or physical admission |
| Lattice matching, interval decisions, Bessel and synthetic Bain mathematics | Domain chapters and supplementary Appendix B, as detailed in the consolidation map below | `chapters/mechanization-status.tex`; `current-library-capability-crosswalk.md` | Bounded treatments of additional source families, with numerical-certificate and material-execution limits; not exhaustive declaration-level coverage |
| Source-neutral Formal proof library versus PRF-05 admission | `chapters/mechanization-status.tex` (`sec:mechanization-library-versus-admission`) | `chapters/proof-architecture.tex` | Proof existence, statement matching, admission, independent backend completion, runtime binding and physical validation remain separate |
| Hermitian eigensystems | `chapters/hermitian-eigensystems.tex` (`ch:training-hermitian-eigensystems`) | `chapters/quantum-states-and-operators.tex`; `chapters/particle-in-a-box-higher-dimensions.tex`; `chapters/projection-and-retained-spaces.tex` | Eigenpairs, spectral decomposition, Rayleigh quotients, degeneracy, projectors, coordinate freedoms, and numerical diagnostics |
| One-dimensional particle in a box | `chapters/quantum-states-and-operators.tex` (`ch:training-quantum-operators`) | `appendices/D-particle-in-a-box-residuals.tex` | Characteristic-equation solution, Born interpretation, and finite representation on $[a,b]$ |
| Differential characteristic equation | `chapters/quantum-states-and-operators.tex` | `chapters/hermitian-eigensystems.tex` | Converts a constant-coefficient operator polynomial into an algebraic root problem |
| Born rule | `chapters/quantum-states-and-operators.tex` | `appendices/A-notation-and-status.tex` | Position density and energy-outcome probabilities |
| Dirichlet Laplacian on an interval | `chapters/quantum-states-and-operators.tex` | `appendices/D-particle-in-a-box-residuals.tex` | Continuum operator, centered difference, and discrete sine eigensystem |
| Two- and three-dimensional particle in a box | `chapters/particle-in-a-box-higher-dimensions.tex` (`ch:training-particle-box-higher-dimensions`) | `chapters/quantum-states-and-operators.tex` | Separable continuum and finite box models |
| Kronecker product and Kronecker sum | `chapters/particle-in-a-box-higher-dimensions.tex` | `chapters/bloch-periodic-finite-differences.tex` | Separate coordinate actions, flattening order, and sparse multidimensional assembly |
| State-space basis Gram metric and metric adjoint | `chapters/symmetry-actions-and-represented-subspaces.tex` | `appendices/A-notation-and-status.tex`; `chapters/sewing-maps-and-periodic-fibers.tex` | Inner products in coefficient bases, not spatial lattice geometry |
| Spatial lattice Gram metric | `chapters/periodic-geometry.tex` | `chapters/bloch-periodic-finite-differences.tex`; `appendices/H-two-dimensional-wannier-reduction.tex` | Intrinsic lengths, angles, and differential geometry |
| Embedded periodic plane | `chapters/periodic-geometry.tex` | `chapters/bloch-periodic-finite-differences.tex` | Distinguishes a full-column-rank $3\times2$ plane from a slab |
| Dual reciprocal basis | `chapters/periodic-geometry.tex` | `chapters/bulk-representations.tex` | Direct--reciprocal duality for square and rectangular bases |
| Metric scalar Laplacian | `chapters/bloch-periodic-finite-differences.tex` (`ch:training-bloch-finite-differences`) | `appendices/H-two-dimensional-wannier-reduction.tex` | Coordinate-aware geometric operator |
| Mixed finite differences | `chapters/bloch-periodic-finite-differences.tex` | `appendices/H-two-dimensional-wannier-reduction.tex` | Nonorthogonal-coordinate stencil |
| Bloch quotient seam | `chapters/bloch-periodic-finite-differences.tex` | `chapters/bulk-representations.tex` | Twisted periodic boundary convention |
| Model adequacy | `chapters/model-adequacy.tex` (`ch:operator-reduction-motivation`) | `chapters/admissible-sets-and-certificates.tex`; `chapters/evidence-for-model-adequacy.tex` | Governing scientific question |
| Candidate family and parameter domain | `chapters/admissible-sets-and-certificates.tex` (`ch:admissible-sets-certificates`) | `chapters/bulk-reduced-models.tex`; `appendices/G-periodic-reduction-experiments.tex` | Separates model parameters, alignment variables, and numerical controls |
| Spectral and operator admissible sets | `chapters/admissible-sets-and-certificates.tex` | `chapters/operator-comparison.tex`; `chapters/bulk-reduced-models.tex` | Simultaneous thresholded criteria for one candidate |
| Spectral fitting and model-class expressivity literature | `chapters/admissible-sets-and-certificates.tex` | `chapters/model-adequacy.tex`; `chapters/operator-comparison.tex`; `citation-audit.md` | Integrates each precedent where its fitting target, candidate-family restriction, or evidence boundary is introduced, while separating these established methods from the proposed witness-or-certificate contribution |
| Common witness and separation certificate | `chapters/admissible-sets-and-certificates.tex` | `chapters/evidence-for-model-adequacy.tex`; `appendices/G-periodic-reduction-experiments.tex` | Distinguishes existence evidence, global separation evidence, and failed search |
| Quadratic-loss geometry and threshold sensitivity | `chapters/admissible-sets-and-certificates.tex` | `chapters/evidence-for-model-adequacy.tex`; `appendices/G-periodic-reduction-experiments.tex` | Ellipsoidal sublevel sets, finite alignment unions, metric dependence, and post-hoc sensitivity boundaries |
| Linear operator and domain | `chapters/quantum-states-and-operators.tex` (`ch:training-quantum-operators`) | `chapters/operator-comparison.tex`; `appendices/C-operator-spaces-compression-alignment.tex` | Mathematical definition and domain qualification |
| Dirac notation | `chapters/quantum-states-and-operators.tex` | `appendices/A-notation-and-status.tex` | Introductory state notation |
| Hamiltonian decomposition | `chapters/quantum-states-and-operators.tex` | `chapters/model-adequacy.tex`; `appendices/C-operator-spaces-compression-alignment.tex` | Operator decomposition before finite representation |
| Orthogonal projection | `chapters/projection-and-retained-spaces.tex` (`ch:training-projection-retained-spaces`) | `chapters/operator-comparison.tex`; `appendices/C-operator-spaces-compression-alignment.tex` | Retained-space construction |
| Embedded spectral residual and energy reference | `chapters/projection-and-retained-spaces.tex` | `appendices/C-operator-spaces-compression-alignment.tex` | Exact discarded-sector identity separated from the energy-zero-dependent full-space embedding convention |
| Spectral projection versus downfolding | `chapters/projection-and-retained-spaces.tex` | `appendices/C-operator-spaces-compression-alignment.tex`; `chapters/mathematics-of-reduction.tex` | Exact invariant-subspace restriction separated from Feshbach--Löwdin elimination and Schrieffer--Wolff block decoupling |
| Projection-induced loss of exact finite range | `chapters/projection-and-retained-spaces.tex` | `chapters/isolated-band-fourier-reduction.tex`; `chapters/composite-band-gauge-alignment.tex`; `appendices/C-operator-spaces-compression-alignment.tex` | Explicit two-band counterexample separating retained spectral exactness, spatial decay, and finite-support model classes |
| Position-space representation | `chapters/quantum-states-and-operators.tex` | `appendices/D-particle-in-a-box-residuals.tex` | Coordinate representation |
| PAW transformation | `chapters/model-adequacy.tex` | `chapters/bulk-representations.tex` | Explanatory contrast; not the active silicon parent |
| Spectral reconstruction | `chapters/projection-and-retained-spaces.tex` | `chapters/model-adequacy.tex`; `appendices/D-particle-in-a-box-residuals.tex` | Exact retained operator versus model-class approximation |
| State space | `chapters/quantum-states-and-operators.tex` | `chapters/projection-and-retained-spaces.tex`; `appendices/A-notation-and-status.tex`; `appendices/C-operator-spaces-compression-alignment.tex` | Operator and comparison prerequisite |
| Finite matrix representation | `chapters/finite-representations.tex` | `chapters/computational-quantities.tex`; `appendices/A-notation-and-status.tex` | Representation contract |
| Basis transformation and gauge | `chapters/finite-representations.tex` | `chapters/composite-band-gauge-alignment.tex`; `chapters/operator-comparison.tex`; `chapters/bulk-representations.tex`; `appendices/C-operator-spaces-compression-alignment.tex` | Generic coordinate freedom followed by periodic gauge constraints |
| Projection, localization, and truncation | `chapters/projection-and-retained-spaces.tex` | `chapters/isolated-band-fourier-reduction.tex`; `chapters/composite-band-gauge-alignment.tex`; `chapters/bulk-representations.tex`; `chapters/bulk-reduced-models.tex` | Distinct retained-space and approximation operations |
| Isolated Bloch band | `chapters/projection-and-retained-spaces.tex` | `chapters/isolated-band-fourier-reduction.tex`; `appendices/G-periodic-reduction-experiments.tex` | Fiberwise rank-one retention separated from phase gauge and localization |
| Periodic-fiber family and basis embedding | `chapters/sewing-maps-and-periodic-fibers.tex` (`ch:training-sewing-periodic-fibers`) | `chapters/periodic-geometry.tex`; `chapters/projection-and-retained-spaces.tex`; `chapters/bulk-representations.tex` | Correlates one admitted ordered basis identity with reciprocal fibers and fractional embedded positions without synthesizing basis identity |
| Reciprocal-shift sewing | `chapters/sewing-maps-and-periodic-fibers.tex` | `chapters/composite-band-gauge-alignment.tex`; `appendices/G-periodic-reduction-experiments.tex`; `appendices/H-two-dimensional-wannier-reduction.tex` | Explicit directed map between reciprocal representatives, including identity, embedding-position, permutation--phase, and plane-wave-index cases |
| Metric-aware symmetry actions, closure, intertwiners and isotypic sectors | `chapters/symmetry-actions-and-represented-subspaces.tex` (`ch:symmetry-actions-represented-subspaces`) | `chapters/sewing-maps-and-periodic-fibers.tex`; `appendices/A-notation-and-status.tex`; `appendices/M-preliminary-silicon-work.tex` | Ordinary finite-group theory with a conditional sector-rank bound; not implemented symmetry software or a silicon sector attribution |
| Projected-subspace, symmetry, and finite-boundary sewing | `chapters/sewing-maps-and-periodic-fibers.tex` | `chapters/bloch-periodic-finite-differences.tex`; `chapters/composite-band-gauge-alignment.tex`; `chapters/bulk-representations.tex` | Keeps distinct state-space identifications separate instead of treating every closure or boundary operation as one generic sewing category |
| Sewn reciprocal loop and Wilson diagnostic | `chapters/sewing-maps-and-periodic-fibers.tex` | `chapters/composite-band-gauge-alignment.tex`; `chapters/operator-comparison.tex`; `appendices/G-periodic-reduction-experiments.tex` | Defines loop orientation, closing shift, endpoint sewing, gauge covariance, and the limitation of full-space holonomy |
| Composite Bloch frame and projector | `chapters/composite-band-gauge-alignment.tex` (`ch:training-composite-band-gauge-alignment`) | `chapters/projection-and-retained-spaces.tex`; `appendices/G-periodic-reduction-experiments.tex` | Higher-rank retained space separated from its gauge-dependent frame |
| Bloch--Wannier bridge | `chapters/composite-band-gauge-alignment.tex` | `chapters/bulk-representations.tex`; `appendices/G-periodic-reduction-experiments.tex` | Derivation from a Bloch frame through a Wannier basis to matrix-valued hoppings |
| Polar frame transport and reciprocal closure | `chapters/composite-band-gauge-alignment.tex` | `chapters/sewing-maps-and-periodic-fibers.tex`; `chapters/bulk-representations.tex`; `appendices/G-periodic-reduction-experiments.tex` | Application of explicit sewing to neighbor-overlap conditioning and closure holonomy without a topology claim |
| Pointwise and global Procrustes alignment | `chapters/composite-band-gauge-alignment.tex` | `chapters/operator-comparison.tex`; `chapters/bulk-representations.tex` | Objective, orientation, principal-angle residual, uniqueness and rank-deficiency boundary, and exact controlled recovery versus a restricted one-unitary family |
| Gauge-dependent block locality | `chapters/composite-band-gauge-alignment.tex` | `chapters/operator-comparison.tex`; `appendices/G-periodic-reduction-experiments.tex` | Complete spectral covariance separated from gauge-sensitive truncation |
| Plane-wave Bloch fiber | `chapters/isolated-band-fourier-reduction.tex` (`ch:training-isolated-band-fourier-reduction`) | `chapters/bloch-periodic-finite-differences.tex`; `appendices/G-periodic-reduction-experiments.tex` | Reciprocal-basis representation of a periodic cosine Hamiltonian |
| Complete hopping transform | `chapters/isolated-band-fourier-reduction.tex` | `appendices/G-periodic-reduction-experiments.tex`; `chapters/bulk-reduced-models.tex` | Finite reciprocal-to-cell Fourier transform and inverse interpolation |
| Finite hopping range and Parseval diagnostic | `chapters/isolated-band-fourier-reduction.tex` | `appendices/G-periodic-reduction-experiments.tex`; `chapters/evidence-for-model-adequacy.tex` | Omitted coefficients, training residuals, and transform-specific norm identity |
| Direct versus Fourier-mediated fitting | `chapters/isolated-band-fourier-reduction.tex` | `chapters/bulk-reduced-models.tex`; `appendices/G-periodic-reduction-experiments.tex` | Conditional route equivalence under a matched uniform design |
| Training and staggered withheld reciprocal meshes | `chapters/isolated-band-fourier-reduction.tex` | `chapters/verification-and-evidence-vocabulary.tex`; `chapters/evidence-for-model-adequacy.tex` | Interpolation and evaluation roles without leakage |
| Energy reference | `chapters/operator-comparison.tex` | `chapters/bulk-representations.tex`; `appendices/I-impurity-effective-mass-models.tex` | Comparison prerequisite |
| Alignment | `chapters/operator-comparison.tex` | `chapters/bulk-representations.tex`; `chapters/impurity-operator-extraction.tex`; `appendices/C-operator-spaces-compression-alignment.tex` | Identified-space comparison |
| Operator residual | `chapters/operator-comparison.tex` | `appendices/B-hilbert-schmidt-and-frobenius.tex`; `appendices/D-particle-in-a-box-residuals.tex` | Comparison metric |
| Evidence classes | `chapters/verification-and-evidence-vocabulary.tex` (`ch:training-evidence-vocabulary`) | `chapters/evidence-for-model-adequacy.tex`; `chapters/preface.tex`; `appendices/A-notation-and-status.tex` | Foundational claim discipline |
| Software verification | `chapters/verification-and-evidence-vocabulary.tex` | `chapters/evidence-for-model-adequacy.tex`; `chapters/current-evidence-boundary.tex` | Contract evidence definition and program-specific application |
| Numerical verification | `chapters/verification-and-evidence-vocabulary.tex` | `chapters/evidence-for-model-adequacy.tex`; `chapters/first-principles-bulk-parent.tex` | Mathematical and convergence evidence |
| Scientific validation | `chapters/verification-and-evidence-vocabulary.tex` | `chapters/evidence-for-model-adequacy.tex`; `chapters/dopant-transferability.tex` | Independent-use evidence |
| Uncertainty quantification | `chapters/verification-and-evidence-vocabulary.tex` | `chapters/evidence-for-model-adequacy.tex`; `chapters/current-evidence-boundary.tex` | Uncertainty evidence boundary |
| Parent-model error | `chapters/preface.tex` | `chapters/bulk-reduced-models.tex`; `appendices/A-notation-and-status.tex` | Error category |
| Numerical error | `chapters/preface.tex` | `chapters/verification-and-evidence-vocabulary.tex`; `chapters/evidence-for-model-adequacy.tex`; `chapters/bulk-reduced-models.tex` | Error category |
| Model-reduction error | `chapters/preface.tex` | `chapters/bulk-reduced-models.tex`; `appendices/F-bulk-silicon-reduction-routes.tex` | Error category |
| Bulk-silicon program | `chapters/bulk-silicon-program.tex` (`ch:physical-problem`) | `chapters/first-principles-bulk-parent.tex` through `chapters/selecting-bulk-representation.tex` | First scientific program |
| First-principles bulk parent | `chapters/first-principles-bulk-parent.tex` (`ch:first-principles-parent`) | `chapters/current-evidence-boundary.tex` | Parent construction and current status |
| Pseudopotential identity | `chapters/first-principles-bulk-parent.tex` | `chapters/bulk-silicon-program.tex` | Numerical identity and provenance |
| Convergence | `chapters/first-principles-bulk-parent.tex` | `chapters/evidence-for-model-adequacy.tex` | Parent numerical verification |
| Bloch representation | `chapters/bulk-representations.tex` (`ch:representations-and-alignment`) | `appendices/G-periodic-reduction-experiments.tex`; `appendices/H-two-dimensional-wannier-reduction.tex` | Periodic representation |
| Disentanglement | `chapters/bulk-representations.tex` | `appendices/F-bulk-silicon-reduction-routes.tex` | Retained-subspace construction |
| Wannier transformation | `chapters/bulk-representations.tex` | `appendices/F-bulk-silicon-reduction-routes.tex`; `appendices/G-periodic-reduction-experiments.tex`; `appendices/H-two-dimensional-wannier-reduction.tex` | Localized representation |
| Wannier localization | `chapters/bulk-representations.tex` | `appendices/G-periodic-reduction-experiments.tex`; `appendices/H-two-dimensional-wannier-reduction.tex` | Gauge selection, not reduction by itself |
| Tight-binding basis and cell representation | `chapters/tight-binding-slater-koster.tex` (`ch:tight-binding-slater-koster`) | `chapters/bulk-reduced-models.tex`; `appendices/F-bulk-silicon-reduction-routes.tex` | Exact ordered localized basis, ordinary-cell coefficients, orbital-center gauge, and reciprocal sewing |
| Slater--Koster two-center construction | `chapters/tight-binding-slater-koster.tex` | `chapters/bulk-reduced-models.tex` | Directed-bond geometry, seven-channel homopolar $sp^3s^*$ matrix, Hermitian reversal, onsite separation, and scientific exclusions |
| Tight-binding--Wannier common-space admission | `chapters/tight-binding-slater-koster.tex` | `chapters/operator-comparison.tex`; `chapters/bulk-reduced-models.tex`; `chapters/current-evidence-boundary.tex` | Full-rank principal-angle gate before an aligned operator residual is defined |
| Bulk tight-binding hierarchy | `chapters/bulk-reduced-models.tex` (`ch:model-reduction`) | `chapters/tight-binding-slater-koster.tex`; `appendices/F-bulk-silicon-reduction-routes.tex` | Nested bulk model classes and reduction criteria |
| Direct reduction route | `chapters/bulk-reduced-models.tex` | `appendices/F-bulk-silicon-reduction-routes.tex` | KS-DFT-to-TB path |
| Wannier-mediated route | `chapters/bulk-reduced-models.tex` | `appendices/F-bulk-silicon-reduction-routes.tex` | KS-DFT-to-Wannier-to-TB path |
| Bulk-model selection | `chapters/selecting-bulk-representation.tex` | `chapters/current-evidence-boundary.tex` | Unresolved model-class decision |
| Doped-silicon program | `chapters/doped-silicon-program.tex` (`ch:doped-silicon-program`) | `chapters/impurity-operator-extraction.tex` through `chapters/dopant-transferability.tex` | Second scientific program |
| Substitutional phosphorus | `chapters/doped-silicon-program.tex` | `chapters/dopant-transferability.tex`; `appendices/I-impurity-effective-mass-models.tex`; `appendices/J-two-dimensional-defect-extraction.tex` | Donor branch |
| Substitutional boron | `chapters/doped-silicon-program.tex` | `chapters/dopant-transferability.tex`; `appendices/I-impurity-effective-mass-models.tex`; `appendices/J-two-dimensional-defect-extraction.tex` | Acceptor and transferability branch |
| Impurity-operator extraction | `chapters/impurity-operator-extraction.tex` (`ch:impurity-operator-extraction`) | `appendices/I-impurity-effective-mass-models.tex`; `appendices/J-two-dimensional-defect-extraction.tex` | Completed spin/1D controls and proposed 2D extension |
| Lattice impurity models | `chapters/lattice-impurity-models.tex` (`ch:lattice-impurity-models`) | `appendices/I-impurity-effective-mass-models.tex`; `appendices/J-two-dimensional-defect-extraction.tex` | Nested impurity model classes |
| Continuum effective-mass model | `chapters/continuum-effective-mass.tex` (`ch:continuum-effective-mass`) | `appendices/I-impurity-effective-mass-models.tex`; `appendices/J-two-dimensional-defect-extraction.tex`; `appendices/K-envelope-theory-luttinger-kohn-burt-ermoneit.tex` | Continuum reduction |
| Envelope-function theory | `appendices/K-envelope-theory-luttinger-kohn-burt-ermoneit.tex` (`app:envelope-theory`) | `chapters/model-adequacy.tex`; `chapters/continuum-effective-mass.tex`; `appendices/I-impurity-effective-mass-models.tex` | Equation extraction and project interpretation |
| Luttinger--Kohn model | `appendices/K-envelope-theory-luttinger-kohn-burt-ermoneit.tex` | `chapters/model-adequacy.tex`; `chapters/continuum-effective-mass.tex` | Bulk, multivalley, and degenerate-band envelope foundation |
| Burt envelope representation | `appendices/K-envelope-theory-luttinger-kohn-burt-ermoneit.tex` | `chapters/operator-comparison.tex`; `chapters/bulk-representations.tex` | Exact band-limited representation and controlled local reduction |
| Ermoneit multivalley theory | `appendices/K-envelope-theory-luttinger-kohn-burt-ermoneit.tex` | `chapters/continuum-effective-mass.tex`; `appendices/I-impurity-effective-mass-models.tex` | Valley-sector projectors, energy-reference invariance, and filtered-local approximation |
| Multivalley envelope equation | `appendices/K-envelope-theory-luttinger-kohn-burt-ermoneit.tex` | `chapters/continuum-effective-mass.tex`; `appendices/I-impurity-effective-mass-models.tex` | Phosphorus continuum foundation and limitation |
| Degenerate-band envelope equation | `appendices/K-envelope-theory-luttinger-kohn-burt-ermoneit.tex` | `chapters/doped-silicon-program.tex`; `chapters/continuum-effective-mass.tex` | Boron continuum foundation and spin--orbit qualification |
| Crossover radius | `chapters/continuum-effective-mass.tex` | `chapters/mathematics-of-reduction.tex` | Proposed atomistic-to-continuum criterion |
| Structured learning | `chapters/structured-learning.tex` (`ch:structured-learning`) | `chapters/dopant-transferability.tex` | Proposed model-class diagnostic |
| Dopant transferability | `chapters/dopant-transferability.tex` (`ch:dopant-transferability`) | `chapters/doped-silicon-program.tex` | Phosphorus-to-boron methodological test |
| Current evidence boundary | `chapters/current-evidence-boundary.tex` (`ch:results-and-limitations`) | `chapters/conclusions.tex`; `appendices/M-preliminary-silicon-work.tex` | Status inventory, not production scientific results |
| Proof architecture | `chapters/proof-architecture.tex` (`ch:proof-program`) | `chapters/mechanization-status.tex` | Proof-package organization |
| Finite-dimensional foundations | `chapters/finite-dimensional-foundations.tex` (`ch:finite-dimensional-foundations`) | `appendices/B-hilbert-schmidt-and-frobenius.tex`; `appendices/C-operator-spaces-compression-alignment.tex` | Exact operator identities |
| Excluded-space reduction | `chapters/mathematics-of-reduction.tex` (`ch:mathematics-of-reduction`) | `appendices/C-operator-spaces-compression-alignment.tex` | Analytical reduction claim |
| Operator-to-observable bounds | `chapters/mathematics-of-reduction.tex` | `appendices/I-impurity-effective-mass-models.tex` | Analytical bridge to declared observables |
| Mechanization status | `chapters/mechanization-status.tex` (`ch:mechanization-status`) | `chapters/current-evidence-boundary.tex` | Formal-proof evidence boundary |
| Notation and status | `appendices/A-notation-and-status.tex` | `chapters/preface.tex` | Reference appendix |
| Hilbert--Schmidt and Frobenius geometry | `appendices/B-hilbert-schmidt-and-frobenius.tex` | `chapters/finite-dimensional-foundations.tex` | Operator-space geometry |
| Particle-in-a-box residual diagnostic | `appendices/D-particle-in-a-box-residuals.tex` | `chapters/quantum-states-and-operators.tex`; `chapters/model-adequacy.tex` | Calculated finite-dimensional identifiability example, separate from the foundational derivation |
| Harmonic-oscillator diagnostic | `appendices/E-harmonic-oscillator-comparison.tex` | `chapters/model-adequacy.tex` | Completed illustrative numerical verification |
| Periodic-reduction experiments | `appendices/G-periodic-reduction-experiments.tex` | `chapters/admissible-sets-and-certificates.tex`; `chapters/bulk-representations.tex`; `chapters/bulk-reduced-models.tex` | Current one-dimensional scalar/composite benchmarks under a cross-dimensional appendix; later dimensional variants require separate frozen evidence |
| Two-dimensional periodic benchmark | `appendices/H-two-dimensional-wannier-reduction.tex` | `chapters/bulk-representations.tex`; `chapters/bulk-reduced-models.tex` | Completed bounded numerical verification with a negative localization result |
| Controlled impurity-extraction benchmarks | `appendices/I-impurity-effective-mass-models.tex` (`app:impurity-model-classes`) | `chapters/impurity-operator-extraction.tex`; `chapters/current-evidence-boundary.tex` | Completed spin-space and one-dimensional synthetic verification |
| Two-dimensional defect-extraction program | `appendices/J-two-dimensional-defect-extraction.tex` (`app:two-dimensional-defect-extraction`) | `appendices/H-two-dimensional-wannier-reduction.tex`; `appendices/I-impurity-effective-mass-models.tex` | Active controlled synthetic task with no result; material transfer remains proposed |
| Candidate contemporary literature | `appendices/L-candidate-contemporary-literature.tex` (`app:candidate-contemporary-literature`) | `citation-audit.md`; `references.bib` | Prospective review queue; bibliography presence is not source acceptance |
| Preliminary silicon evidence | `appendices/M-preliminary-silicon-work.tex` (`app:preliminary-silicon-work`) | `chapters/first-principles-bulk-parent.tex`; `chapters/tight-binding-slater-koster.tex`; `chapters/current-evidence-boundary.tex`; `appendices/F-bulk-silicon-reduction-routes.tex` | Bounded tutorial and finite-setting records, an external read-only Wannier decomposition prototype, and one blocked rank-deficient $sp^3s^*$ common-space admission; no fit or production validation |

## Consolidation map: former Appendix N

Appendix N is retired; the composition now includes **13 appendices**, with no
replacement catch-all appendix. Its existing mathematical treatments have one
expository home each, with the following reading route:

| Topic | Current home | Preserved boundary |
|---|---|---|
| Pareto definitions, feasibility, independent cost and exact finite checks | `chapters/admissible-sets-and-certificates.tex`, `sec:admissible-finite-decisions` | Filtering preserves threshold existence, not arbitrary minimum cost or scientific admission. |
| Interval decisions and first-passing boundaries | Same chapter, `sec:admissible-interval-cutoff` | Actual enclosures, unresolved versus rejected, all earlier allowed cutoffs decisively rejected; no monotonicity assumption or changed rank gate. |
| Finite lattice barrier and interface coordinates | `chapters/bloch-periodic-finite-differences.tex`, `sec:lattice-barrier-matching` | Explicitly a different, open-lead boundary problem from Bloch-periodic seams; transfer/amplitude algebra is not a flux-probability or continuum-convergence result. |
| Normalized torus/Bessel coefficients | `chapters/composite-band-gauge-alignment.tex`, `sec:gauge-constrained-bessel` | Continuous normalized averages versus finite sampled transforms; independent coordinates versus dependent bonds. |
| Supplementary kernel and shell-tail derivations | Existing `appendices/B-hilbert-schmidt-and-frobenius.tex`, `sec:bessel-truncation-bounds` | Scalar Parseval calculation, not an identification with matrix operator norms; conditional exact bounds do not certify floating evaluation. |
| Synthetic Bain metric and integer-coordinate bridge | `chapters/periodic-geometry.tex`, `sec:synthetic-bain-geometry` | Units, fixed reduced versus Cartesian coordinates, and the finite-quotient applicability conditions. |
| Synthetic Bain common state space | `chapters/bulk-representations.tex`, `sec:synthetic-bain-common-space` | Explicit cell permutation and internal-component roles, not material strain response, selected execution or validation. |

Legacy equation labels and the interval/Pareto section aliases remain at their
new homes. The obsolete umbrella appendix label is retired with its references;
the mechanization chapter links directly to the relevant sections. Source
inventories and implementation crosswalks remain in repository documentation.
No new mathematics, source-coverage closure, scientific settings or calculation
results are established by this editorial consolidation.

## Navigation rules for agents

1. Start with the primary source listed above.
2. Follow its LaTeX label and explicit cross-references before searching for
   repeated terminology.
3. Use appendices for derivations and controlled examples, not as authority for
   scientific settings or completed results.
4. Check `chapters/current-evidence-boundary.tex` before describing a
   capability or numerical outcome as completed.
5. Consult the applicable owning specification, proof package, computational
   record, or provenance artifact before treating manuscript prose as a
   scientific or software contract.
