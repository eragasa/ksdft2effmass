# Reader-oriented research protocol draft

`protocol.tex` composes the six-section scientific chapters. This is a draft,
not an automatic replacement for the bound methodology under `research-protocol/`.

The [opening chapter](chapters/study-location-and-computational-environment.tex)
now introduces the scientific aim, physical model/retained operator/matrix
hierarchy, comparison sequence and limitations. Its existing filename and label
are retained for stable links; its reader title is **Scientific Aim and
Computational Setting**. Operational details are in the separate
[environment notes](computational-environment-notes.md), with the
[former chapter preserved verbatim](editorial-history/first-chapter-before-scientific-rewrite.tex.txt).
The [source inventory](first-chapter-scientific-setting-sources.json) distinguishes
the historical environment inspection from this editorial rewrite. No new
inspection, installation, calculation, source selection or scientific acceptance
is implied.

Build from this directory into a fresh output folder outside the source tree:

```sh
latexmk -lualatex -interaction=nonstopmode -halt-on-error \
  -output-directory=/absolute/path/to/output protocol.tex
```

The reader now uses the project's existing biblatex/Biber toolchain; `latexmk`
automatically runs Biber. No installation or Python dependency change is required.
Build into a **fresh output directory** rather than reusing BibTeX-era `.bbl` files.
Resources are explicitly located from this directory. The existing `.latexmkrc`
retains its original `BIBINPUTS` setting; no relaxed `openout_any` or forced build
is used, and original bibliographies are not copied or edited.

Three reference scopes keep the reader's 11 cited entries, all 31 paper entries,
and the deck's 63 selected entries separate. The last scope reads the unchanged
138-entry monograph resource; its 75 other entries are not silently added to the
deck list. Separate numbering is local to each list. The
[source catalogs](bibliography/source-reference-catalogs.tex) preserve original
case-sensitive keys and metadata variants without adjudicating them. The
[integration inventory](bibliography-integration-sources.json) records resource
and entry identities, citation locations and 27 shared-DOI groups; shared DOI is
not proof of bibliographic equivalence. Historical crosswalk citation inventories
are retained separately from this present-reader inventory.

G11 integration is supplied, but authentic bibliographic and claim-to-source
review remains **MUST_FIX**. No external verification, new access dates or fresh
scientific citation claims are implied. Complete citation coverage remains
separately tracked in `technical-report-coverage.md`.

The [retained-record citation check](citation-support-review.md) examines the
six existing inline citation groups across three chapters, not every scientific
claim in all 24 chapters. It separates four bounded record-supported roles from
seven sources needing primary-text reading. The associated wording has been
narrowed without changing equations, numerical results, citation keys or source
bibliographies. The other 21 chapters have no inline citations; that is neither
approval nor a blanket finding of unsupported claims. Full authentic reference
and contextual review remains incomplete.

The [ICMSEP paper/presentation crosswalk](icmsep-coverage-crosswalk.md) accounts
for every paper heading and source frame, including appendices and backups,
and compares existing figure bytes with this draft. Its
[machine-readable inventory](icmsep-coverage-crosswalk.json) binds source versions
and records covered, partial and missing topics. Whole-paper/deck scientific
coverage remains incomplete; this editorial audit adds no chapter or result.
The crosswalk is bound to the current chapter bytes: later chapter changes require
coverage reassessment, not merely replacing hashes.

The [finite-rank proof chapter](chapters/finite-rank-gauge-locality-separation.tex)
now documents the already existing generic two-point theorem and its strictly
ordered N-level analytic-parent instance. Its
[source observations](rank-n-proof-chapter-sources.json) distinguish publication-time
status from inspected source statements. No Formal source, build, promotion or
scientific gate is updated.

The [rank-two theory chapter](chapters/rank-two-compatibility-geometry.tex) now
explains the loss derivation, global real-rotation alignment, ellipse containment,
strict-scale infima, Bessel thresholds and conditional residual--power identity,
including the presentation's periodic-d family. It reuses the original analytic
storyboard panel with its design-status caveat. Its
[source inventory](rank-two-theory-chapter-sources.json) binds the unchanged
publication, protocol, bibliography and figure.

The [dispersive benchmark chapter](chapters/dispersive-rank-two-benchmark.tex) now
documents the four-state parent, retained-frame transport/sewing, finite Fourier
and cutoff operands, sampled outcomes and failures. Nine unchanged figures retain
their development or bounded direct-v2 identities. Its
[source inventory](rank-two-benchmark-chapter-sources.json) preserves the failed v1,
identical calculation bytes in passing unsealed v2, incomplete five-scale coverage,
unresolved refinement and the paper/preview mesh-description mismatch. No Formal
work, numerical replay, plot regeneration or execution authorization follows.

The [proposed-outlook chapter](chapters/proposed-outlook-and-physical-branch-dependencies.tex)
now documents S32/G10's four proposed directions and their dependencies. Its
[source inventory](proposed-outlook-chapter-sources.json) preserves adopted
silicon branch authority and the unspecified EPL-like wording. No new material,
study, settings, source, remedy or workflow is selected or executed.

The [cross-owner evidence/readiness chapter](chapters/cross-owner-evidence-and-publication-readiness.tex)
now supplies G08's inventory and claim/readiness boundaries. Its
[source and owner inventory](evidence-readiness-chapter-sources.json) distinguishes
bounded verification, source-time availability and public deposition. It does
not establish present public availability, scientific acceptance or permission
to submit, deposit or release.

The [comparison-families/source-hypotheses chapter](chapters/untested-reduction-families-and-source-hypotheses.tex)
now supplies G07's proposed alternatives and discriminating questions. Its
[source inventory](comparison-hypotheses-chapter-sources.json) separates window
algebra from new source construction and causal evidence. No alternative is
implemented or selected. Five cited bibliography entries are copied verbatim
from the original paper; the wider bibliography audit remains open.

The [native-shell/refitting-method chapter](chapters/native-shell-refitting-methods-and-frozen-controls.tex)
now supplies all 18 shell radii, analytic derivatives and degeneracy scope,
optimizer controls, record filters/tie rules, reported bound activity and full
saved scale vectors. Its [source inventory](shell-refitting-methods-chapter-sources.json)
closes the G06 narrative gap without a new fit or acceptance decision.

The [fidelity/band-edge evaluation chapter](chapters/silicon-fidelity-and-band-edge-evaluation-procedures.tex)
now supplies mesh roles, valley capture, Cartesian stencils, mass units and
cluster-transport/least-squares details, with the complete frozen-witness RMS
ratio table. Its [source inventory](fidelity-evaluation-procedures-chapter-sources.json)
retains script limitations and the initial bound-limited search. The remaining
shell/refitting inventory now has its own chapter; no calculation is replayed.

The [silicon representation/gauge procedure chapter](chapters/silicon-representation-and-gauge-procedures.tex)
now explains native coefficients, convolution, alignment objectives, Givens
indices, FCC metric and the conversion ledger. Its
[source bindings](silicon-gauge-procedures-chapter-sources.json) retain the
protocol/request cutoff disagreement and unavailable removed-mode operands.
This is narrative coverage, not policy reconciliation or numerical reconstruction.

The [software/types/human–LLM chapter](chapters/scientific-software-types-and-human-llm-development.tex)
now documents the stack, explicit scientific identities, operator-guided loop
and historical source-time counts. Its [source inventory](software-llm-chapter-sources.json)
does not claim remeasured counts, independently authenticated external revisions,
LLM productivity evidence or new Formal/runtime certification.

The [PIAB/QHO calibration chapter](chapters/finite-representation-piab-qho-calibration.tex)
now separates continuum and finite eigensystems, invariant retention, residual
meaning, finite-box closure and explicit common-coordinate pullback. Eleven
unchanged execution figures and their [source bindings](piab-qho-calibration-chapter-sources.json)
retain unsealed finite-problem evidence status. No numerical replay, cross-grid
post-analysis, Formal check or scientific adoption follows.
