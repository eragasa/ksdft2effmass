# Reader citation support: bounded retained-record review

## What was checked

All 24 compiled chapter sources were scanned for inline citations. There are
six citation groups, containing 11 distinct keys, in three chapters:

- The Vogl Empirical Control and LCAO Construction;
- Optimizer Trajectories and Decision History;
- Untested Reduction Families and Source Hypotheses.

The remaining 21 chapters have no inline literature citations. That observation
is **not** a finding that their claims are unsupported, nor a pass on those
claims: they include project definitions, derivations, retained results and
internal source inventories. This review does not independently verify all
such material or identify every place where a new external citation is needed.

The check compares each existing citation's local role with retained bibliography
entries, the source paper's corresponding passages, the technical report,
the Vogl source audit and the pinned-workflow adaptation decision. No external
lookup or fresh primary-source reading was performed. Historical records of
source inspection are not represented as fresh inspection. The companion
[citation-support-review.json](citation-support-review.json) gives per-key
judgments and an inventory of every chapter, including the uncited ones.

## Results, source by source

| Cited source | Local role and retained support | Limit or action |
|---|---|---|
| Vogl, Hjalmarson and Dow (1983) | The control's empirical-model attribution is supported at the retained-record level by the calculation-owned source audit. It records printed pages 367–368, a retrieved-PDF hash, accepted Table 1 identities and a paper-to-code crosswalk. | No fresh reading or authentication of the original PDF, no new transcription check, and no material validation. |
| Harrison (1980) | Listed as LCAO background by the older technical report. | The book was not read here. Wording no longer implies that it was checked for the displayed hybrid transform or matrix entries. Primary-text review needed. |
| Chadi and Cohen (1975) | Listed as tight-binding background by the older report; title and bibliographic entry are retained. | The article was not read here. Exact support for the local tetrahedral construction remains unchecked. Primary-text review needed. |
| Mahdisadjadi development Gist | The technical report records the historical development-lineage inspection and its limited cross-check role. | Retained-record support only: no fresh Gist visit, identity or license check. Not a scientific replacement for Vogl, permission to copy code, or a current licensing conclusion. |
| Notebook attributed to Simon Phillpot (2026) | The technical report records attribution within the inspected notebook, dates, numerical cross-check and code non-import boundary. | Retained-record support only: no new authorship authentication, notebook inspection, licensing conclusion or numerical verification. |
| AiiDA Wannier90 Workflows 3.1.0 pinned commit | The calculation-owned precise-adaptation decision records the exact commit, YAML/builder hashes and limited parameter adaptation. | The bibliography's earlier moderate-protocol inspection note does not establish the later precise tuple by itself. Wording now identifies the separate retained decision. No new upstream checkout or workflow execution. |
| Sakuma (2013) | The paper groups this citation with proposed symmetry alternatives; its retained title concerns symmetry-adapted Wannier functions. | A title is only a literature lead, not method verification or evidence of improved silicon support. Primary-text review needed. |
| Gresch and coauthors (2018) | The grouped citation's retained title concerns symmetrized Wannier-like tight-binding construction. | No fresh check of the method, assumptions or applicability. Do not infer every proposed symmetry intervention from the group. Primary-text review needed. |
| WannSymm: Zhi and coauthors (2022) | Its retained title identifies a symmetry-analysis code for Wannier orbitals. | The title/entry does not establish constrained-fitting capability. The reader now makes that limitation explicit. Primary-text review needed. |
| Vitale and coauthors (2020) | The retained title identifies automated high-throughput Wannierisation; the paper uses it as motivation for a proposed source comparison. | Does not establish the joint parent-error/locality mechanism or improvement of this silicon source. Primary-text review needed. |
| Qiao, Pizzi and Marzari (2023) | The retained title identifies projectability disentanglement; the paper uses it as a literature lead. | Applicability conditions and any stronger causal inference remain unchecked. Primary-text review needed. |

Four entries therefore have **bounded retained-record support** for their stated
historical/model-attribution roles. Seven require **primary-text review** for
the associated literature claims. Neither category means that a reference has
been freshly authenticated, read in full, or shown to validate silicon.

## Changes to the reader

The Vogl chapter now distinguishes background references from checked model
conventions. The symmetry chapter no longer lets a grouped citation appear to
attribute all three interventions to each source; in particular it does not
assign constrained fitting to WannSymm on bibliographic evidence alone. Its
projectability references remain literature leads, not evidence for the
proposed shared causal mechanism. The optimizer chapter identifies the precise
adaptation decision separately from the earlier moderate-protocol bibliography
note. Citation keys and the six groups are preserved.

All model equations, numerical displays, figures, parameter tables, inputs and
scientific settings are unchanged. The other 21 chapter texts are unchanged.
The original paper, deck, bibliography files and source-audit/decision records
are not rewritten to agree with this reader.

## What remains

Obtain and read the seven primary sources against the exact local claims before
marking their support verified. A later comprehensive attribution review should
also examine uncited background claims in the other chapters. The paper/deck
reference catalogs are not attached to new reader claims merely because they
are printed; this review does not certify all 31 paper entries, 63 deck-selected
keys or 138 monograph resource entries. Metadata conflicts such as the two
Shankar publisher records remain unadjudicated.

The monograph's older citation audit explicitly calls its general source-
discovery recommendations prospective. Its later bounded checks do not turn it
into a blanket certificate for this reader. The present review likewise does
not close authentic bibliographic review, physical validation, independent
numerical reconstruction or publication qualification. No calculation,
confirmation-data access, Formal update, dependency change, commit or publication
is authorized or performed by this review.
