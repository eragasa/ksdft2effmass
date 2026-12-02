# Technical report → reader-oriented protocol

This records the comparison with both technical reports. It is a content map,
not numerical validation or adoption of new calculation settings. The bound
methodology files remain unchanged.

## Source-scoped bibliography integration

The [source reference catalogs](bibliography/source-reference-catalogs.tex) now
integrate 31 paper entries and the deck's 63 selected keys from the unchanged
138-entry monograph resource, separately from the reader's 11 cited entries.
The [integration inventory](bibliography-integration-sources.json) binds exact
case-sensitive keys, retained metadata differences and source citation locations.
The bibliography-integration step changed the reader's rendering backend to
biblatex/Biber without changing its 24 chapter texts. The later scientific
opening rewrite is recorded below; original bibliography files and four frozen
methodologies remain unchanged.
Successful rendering does not authenticate references or establish claim support.
G11 remains MUST_FIX for authentic citation/context review. The bibliography
integration did not address the opening narrative or deferred figure parity.
No Formal or scientific acceptance is advanced.

## Retained-record citation check

A [bounded review](citation-support-review.md) now accounts for all 24 reader
chapters and checks the six existing inline citation groups against retained
records. It identifies four record-supported attribution/provenance roles and
seven sources still needing primary-text review. The Vogl background, grouped
symmetry/projectability references and precise-workflow attribution have been
qualified accordingly. The original bibliographies, model equations and results
remain unchanged. This is not an external authentication or an exhaustive review
of uncited background claims; complete citation support remains open.

## Scientific opening

The first chapter now explains the study's scientific purpose, physical model,
retained operator, finite matrix, distinct error sources and evaluation roles.
Dated location/package observations have moved to
[environment notes](computational-environment-notes.md), and the former chapter
is preserved verbatim as an uncompiled historical text. This supplies the
opening narrative requirement and the paper's physical-model/operator/matrix
topic; it does not resolve missing numerical operands, source adequacy, atomic
alignment, authentic citation review or physical validation. The other 23
chapter texts are unchanged.

## Narrative report v2

The v2 scientific topics are now described in the following mini-paper chapters.
The band-edge chapters use the retained version-3 layout figures; the original
v2-report figure versions remain intact. The new gauge chapter includes all nine
figures required by the older report, rather than only the three highlighted in v2.

| Report topic | Protocol chapter |
|---|---|
| Wannier representation and gauge freedom | [gauge-alignment-and-locality](chapters/gauge-alignment-and-locality.tex) |
| Matrix fidelity and spectral fidelity | [literal-and-refitted-shell-reduction](chapters/literal-and-refitted-shell-reduction.tex) |
| Why band-edge fidelity is separate | [gauge-alignment-and-locality](chapters/gauge-alignment-and-locality.tex); [literal-and-refitted-shell-reduction](chapters/literal-and-refitted-shell-reduction.tex); [conduction-band-fidelity](chapters/conduction-band-fidelity.tex); [valence-band-fidelity](chapters/valence-band-fidelity.tex) |
| Represented source and scope | [gauge-alignment-and-locality](chapters/gauge-alignment-and-locality.tex) |
| Constructed gauge attack | [gauge-alignment-and-locality](chapters/gauge-alignment-and-locality.tex) |
| Literal native-shell reductions | [literal-and-refitted-shell-reduction](chapters/literal-and-refitted-shell-reduction.tex) |
| Refitted shell models | [literal-and-refitted-shell-reduction](chapters/literal-and-refitted-shell-reduction.tex) |
| Frozen fidelity ladder | [conduction-band-fidelity](chapters/conduction-band-fidelity.tex) |
| Comprehensive band-edge analysis | [gauge-alignment-and-locality](chapters/gauge-alignment-and-locality.tex); [literal-and-refitted-shell-reduction](chapters/literal-and-refitted-shell-reduction.tex); [conduction-band-fidelity](chapters/conduction-band-fidelity.tex); [valence-band-fidelity](chapters/valence-band-fidelity.tex) |
| Spectrum-preserving gauge changes redistribute locality | [gauge-alignment-and-locality](chapters/gauge-alignment-and-locality.tex) |
| Literal shell deletion retains most of the source at tight errors | [literal-and-refitted-shell-reduction](chapters/literal-and-refitted-shell-reduction.tex) |
| Shell refitting creates genuine two-loss tradeoffs | [literal-and-refitted-shell-reduction](chapters/literal-and-refitted-shell-reduction.tex) |
| The 408-point inventory understates broader error | [conduction-band-fidelity](chapters/conduction-band-fidelity.tex) |
| Band-edge features are more demanding than global RMS | [gauge-alignment-and-locality](chapters/gauge-alignment-and-locality.tex); [literal-and-refitted-shell-reduction](chapters/literal-and-refitted-shell-reduction.tex); [conduction-band-fidelity](chapters/conduction-band-fidelity.tex); [valence-band-fidelity](chapters/valence-band-fidelity.tex) |
| Moderate reduction damages the degenerate valence edge | [valence-band-fidelity](chapters/valence-band-fidelity.tex) |
| Locality is representation-dependent | [gauge-alignment-and-locality](chapters/gauge-alignment-and-locality.tex) |
| Refitting helps, but support remains the dominant resource | [literal-and-refitted-shell-reduction](chapters/literal-and-refitted-shell-reduction.tex) |
| A fitting inventory is not an interpolation guarantee | [conduction-band-fidelity](chapters/conduction-band-fidelity.tex) |
| Band edges should be treated as first-class objectives | [conduction-band-fidelity](chapters/conduction-band-fidelity.tex); [valence-band-fidelity](chapters/valence-band-fidelity.tex) |
| What the study establishes | [gauge-alignment-and-locality](chapters/gauge-alignment-and-locality.tex); [literal-and-refitted-shell-reduction](chapters/literal-and-refitted-shell-reduction.tex); [conduction-band-fidelity](chapters/conduction-band-fidelity.tex); [valence-band-fidelity](chapters/valence-band-fidelity.tex) |
| Limitations and next steps | [gauge-alignment-and-locality](chapters/gauge-alignment-and-locality.tex); [literal-and-refitted-shell-reduction](chapters/literal-and-refitted-shell-reduction.tex); [conduction-band-fidelity](chapters/conduction-band-fidelity.tex); [valence-band-fidelity](chapters/valence-band-fidelity.tex) |
| Reproducibility | [gauge-alignment-and-locality](chapters/gauge-alignment-and-locality.tex); [literal-and-refitted-shell-reduction](chapters/literal-and-refitted-shell-reduction.tex); [conduction-band-fidelity](chapters/conduction-band-fidelity.tex); [valence-band-fidelity](chapters/valence-band-fidelity.tex) |

## Older calculation-status report: parent/source material now documented

[Parent-Model and Wannier-Source Qualification](chapters/parent-model-and-source-qualification.tex)
covers historical parent settings, finite-setting convergence limits, the required
production qualification question, provider/structural/physical status distinctions,
and the separate C4 and C6 parent-fidelity outcomes. The preserved settings
reconciliation and current C6 result take precedence over stale historical
"current" or "next" wording in the older report. Its contextual parent-path plot
is included unchanged; no calculation, path-gap replacement or qualification is
inferred from the figure.

The chapter also explains why optimizer excursions are not by themselves arithmetic
failure, and why changing physical branches requires new qualification. This does
not by itself replace the detailed trajectory/decision chapter below.

## Older calculation-status report: empirical control now documented

[The Vogl Empirical Control and LCAO Construction](chapters/vogl-empirical-control-and-lcao.tex)
carries the external-control section and both supplemental technical notes into
a six-section chapter: the accepted table, tetrahedral basis transform, Bloch
phases, structure factors, matrix assembly, software controls, five transcription
disagreements and implementation provenance. All eight original control files
remain unchanged. The original report bibliography supplies the chapter's five
citations; this is not yet complete bibliographic consolidation for the book.

## Retained-space bridge and common-space rank failures now documented

[The Retained-Space Bridge and Its Rank Failure](chapters/retained-space-bridge-and-rank-failure.tex)
explains the physical/coordinate/metric distinctions, trial transform, raw gate
and normalized principal angles. It preserves S110 versus CSD1 values, the
failed CSD1-V correlation, corrected run 002 and rejected repeat. Trial scaling,
the fixed-window Gamma obstruction and sampled cap feasibility remain separate
from a new localized source or adopted remedy. Geometric index orbits do not
complete electronic symmetry diagnosis. No saved numerical result was replayed.
Its source inventory binds the unchanged originals and both verifier attempts.

## Optimizer trajectories and localization decisions now documented

[Optimizer Trajectories and Decision History](chapters/optimizer-trajectories-and-decision-history.tex)
covers the initial unwindowed failures, eight conduction-frozen diagnostics,
the retained long-CG transient plateau and later excursions, prospective tolerance
policy, lower-energy frozen construction, C6 failures and staged C6-B20-W21 route.
Unexecuted C6-T1 and the superseded hybrid preflight are not counted as runs.
Native completion, both optimizer gates, structural eligibility, coordinate-reference
repair and scientific acceptance remain distinct. The pinned workflow citation
uses the unchanged report bibliography. No localization or trajectory analysis
was repeated. This closes the localization-trajectory narrative, not the separate
joint spectral/operator decisions or residual-attribution coverage addressed below.

## Joint decisions, development comparisons and residual attribution now documented

[Joint Decisions, Development Comparisons and Residual Attribution](chapters/joint-decisions-and-residual-attribution.tex)
explains common-witness feasibility, distinct RMS/maximum metrics and conditional
operator-residual bookkeeping. It carries the unchanged S40 parent comparison and
hidden-oracle role correction, S100 failure/incomplete-report chronology, S105
full-support decision and unresolved interval-synthesis v1/v2 records into a
six-section chapter. The two existing version-3 supplementary maps are included
unchanged and are not relabeled as interval frontiers or prospective acceptance.
The 402-point values remain unopened. This documents the confirmation boundary;
it does not complete confirmation or independently reconstruct the saved results.

## Verification, retention and human decisions now documented

[Verification, Retention and Human Decisions](chapters/verification-retention-and-human-decisions.tex)
separates evidence classes, independent numerical reconstruction after the shared
parser boundary, technical review, scientific adoption and execution permission.
The saved completion flags remain bounded to geometric index relations; both
verifier attempts and the later correlation retain their original identities.
The chapter explains no-overwrite limits, location records, preserved source and
the immutable checkpoint archive without changing those records. Its CSD/HF
ledger is narrative, not a new gate certificate: CSD2, human CSD3 and an accepted
successor handoff remain uncompleted, and the 402-point values remain unopened.

## Remaining editorial and coverage work

The technical-report topics above now have narrative chapter homes. This is a
topic-level mapping, not a line-by-line completeness audit or scientific acceptance.
Consolidated bibliographic treatment remains incomplete: original bibliographies
are retained, but the reader draft does not yet reproduce their complete citations.

Wider ICMSEP paper/presentation subjects are **not yet complete as reader-oriented mini-papers**.
The [separate source-bound crosswalk](icmsep-coverage-crosswalk.md) now inventories
every paper heading and presentation frame, including backups and figure identities.
Remaining gaps include proposed outlook,
plus partially documented silicon methods and incomplete citations. These topics
must not be marked finished merely because a frozen methodology or existing
calculation contains relevant evidence.
The existing finite-rank separation proof now has a
[six-section reader chapter](chapters/finite-rank-gauge-locality-separation.tex);
it was missing from the draft, not absent as a proof. The separate
[rank-two theory chapter](chapters/rank-two-compatibility-geometry.tex) now covers
loss geometry, clipping, strict-scale infima, Bessel laws and the conditional
residual--power identity, including the periodic-d family and existing analytic
illustration. The [dispersive benchmark chapter](chapters/dispersive-rank-two-benchmark.tex)
now supplies the saved numerical narrative separately: seven development figures,
two bounded direct-v2 diagnostics, failure/retry chronology, unresolved refinement,
incomplete retained scope and the disclosed paper/preview mesh mismatch. No Formal
source, build or promotion status changes. The
[PIAB/QHO calibration chapter](chapters/finite-representation-piab-qho-calibration.tex)
now gives the finite/continuum, invariant-compression, finite-box and
common-coordinate examples their own narrative home with eleven unchanged
execution figures. This supplies no rigorous continuum error bars or silicon
validation. The
[software/types/human–LLM chapter](chapters/scientific-software-types-and-human-llm-development.tex)
now supplies the presentation's stack, type and development-loop context while
preserving the original inventory scopes and source-time values. No new census,
external revision authentication or Formal update follows. The
[representation/gauge procedure chapter](chapters/silicon-representation-and-gauge-procedures.tex)
now supplies explicit coefficient/convolution, alignment-objective, Givens,
FCC-metric and ledger definitions. Historical cutoff and pair-index wording
disagreements are disclosed, not silently reconciled; missing cyclic matrices
and removed power remain numerical-reconstruction limits. The
[fidelity/evaluation procedure chapter](chapters/silicon-fidelity-and-band-edge-evaluation-procedures.tex)
now details mesh roles, valley capture, Cartesian stencils, curvature units,
cluster transport and the complete frozen-witness ratio table. Original scripts'
fallbacks and stage-specific residual definitions remain explicit. G06 is now
documented through the new
[native-shell/refitting-method chapter](chapters/native-shell-refitting-methods-and-frozen-controls.tex),
including full radii, gradients, controls, record filters and saved vectors.
This closes narrative coverage only. The new
[comparison-families/source-hypotheses chapter](chapters/untested-reduction-families-and-source-hypotheses.tex)
also supplies G07's proposed-work narrative without executing alternatives or
selecting remedies. The
[cross-owner evidence/readiness chapter](chapters/cross-owner-evidence-and-publication-readiness.tex)
also supplies G08's owner inventory, convention-versus-reconstruction scope and
source-time availability/submission boundaries. It does not publish, deposit or
promote scientific results. The
[proposed-outlook chapter](chapters/proposed-outlook-and-physical-branch-dependencies.tex)
now supplies S32/G10's four-direction planning narrative without selecting or
executing future work. Bibliography and environment work remain open. The
wider ICMSEP paper/presentation coverage request also remains open.

## Source locations

- [Narrative report v2](../technical-report/v2/technical-report-v2.tex).
- [Calculation-status report](../technical-report/technical-report.tex).
- [Exact source files and figure hashes](technical-report-chapter-sources.json).
- [Existing band-edge source bindings](band-edge-chapter-sources.json).
