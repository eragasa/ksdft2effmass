# Common-space family ownership and file map

**Frozen pre-move planning baseline.** The later
[CSD1 checkpoint rehome](../csd1-checkpoint-001/README.md) is now applied for seven
of these paths. The later [CSD1-V rehome](../csd1v-checkpoint-001/README.md) applies
twelve more, bringing the applied total to nineteen paths. Their per-file records
supersede the proposed locations without rewriting this original inventory.
The [third tranche](../window-diagnostics-001/README.md) rehomes 22 diagnostic
files, bringing the applied total to 41 paths. Its six shared source-admission
records were left in place at that step. They have since moved unchanged to
[`protocol/input-records/`](../../input-records/), as recorded in the
[input-record move](../source-records-001/README.md). This brings the total to 47
original paths moved; the old window directory is gone. The original TSV remains
the pre-move inventory, including its then-unresolved choices.
This refines the [canonical layout proposal](../../../canonical-layout-migration.md),
not the physical/mathematical specification, scientific gates or execution authority.

## Proposed scientific owners

```text
reduction/common-space/
├── rank-diagnosis/
├── independent-verification/
└── window-diagnostics/
```

`file-map.tsv` records 83 pre-move files, their observed byte identities,
scientific/software roles and proposed destinations. It covers `common_space/`
and the four analysis roots for the S110 stop, CSD1 producer, CSD1-V verifier and
window diagnostics. It excludes generated caches. It is not an executed migration
receipt or a set of newly admitted scientific trust roots.

There are 47 provisional destinations and 36 explicit holds:

- 29 incubation-package files need source ownership/dependency reconciliation;
- six source-meaning/admission documents were initially held; their shared use is
  now represented by `protocol/input-records/`, without changing their contents;
- the legacy fit/gate source needs its historical implementation association resolved.

A blank destination is a deliberate hold, never permission to discard a file.
A nonblank destination is still subject to incoming-binding reconciliation.
Proposed execution-directory labels preserve the existing records; they do not
create new execution identities/outcomes or turn a stopped gate into a completed fit.

## Why a directory-wide move is unsafe

1. **Shared policy is inside the verifier namespace.** The producer consumes
   `verification.native_inputs` and the trust-scope enum in
   `verification.source_admission`. These are shared source contracts/policy, not
   evidence that the producer calls the independent verifier's numerical route.
   Native parsing remains with Simulations. Moving the entire verifier namespace
   into one calculation owner would misplace the shared boundary.
2. **Reusable arithmetic and case policy are mixed.** `diagnostics/diagnosis.py`
   contains request/identity records, source authentication, rank reconstruction,
   uncertainty handling and persistence. The verifier likewise mixes generic exact
   matrix/enclosure mechanisms with the case's declared coordinates/conventions.
   Establish reviewed owners before moving reusable behavior; do not introduce a
   new generic shared-code package or quietly select a dependency migration.
3. **Window replay has a private numerical dependency.** `reproduce.py` imports
   `_ExactMatrix` and uses its authenticated archived numerical reference. It cannot
   be relocated as a supposedly standalone or independent verifier action.
4. **Source authority is not just window evidence.** The six `source-*`/`s30-*`
   records beside the window checkpoint bind source meaning used by multiple routes.
   Their location does not make them window-selection authority or let them be split
   without preserving every adoption/review binding.
5. **Historical implementation identity needs care.** A current script matching a
   README's digest is not by itself complete execution causality/provenance. Preserve
   `run_definition_fit.py` without relabelling it as newly authenticated as-run code.

## Preserved capsules and reference checks

The existing window manifest's 15 input/result/original-script members and the
successful verifier manifest's ten implementation members were checked against
those manifests' declared sizes/digests. This is identity checking, not numerical
reconstruction, scientific validation or proof of complete source causality.

The proposed window rehome preserves its current capsule-relative paths intact.
It does not pretend that this collection was one atomic numerical execution or
already conforms to the full maintained package lifecycle. CSD1-V run 001, run 002,
and later rejected-repeat/correlation receipts retain their separate chronology.
Equal-content authored inputs and consumed copies remain distinct declared roles;
checksums alone do not justify deduplicating them.

The initial-tree scan found 322 literal-path/digest-mention edges. The detailed
scope and import inventory are retained with the working consolidation audit.
These counts are not exhaustive incoming-binding closure: relative paths, dynamic
`Path.parents`/`sys.path` composition, other checkouts and historical revisions
still require explicit disposition before retirement.

## Next implementation boundary

First close the exact source/input/result/review path replacements and package-relative
locators for a bounded rehome. A data/adapter-only tranche may leave the existing
incubation package unchanged, with that residual boundary explicit; it must not
claim full legacy retirement. Folder organization does not itself require an
upstream mathematics migration. Before moving or extracting the incubation code,
resolve its shared policy and reusable-arithmetic owners through the separate
reviewed migration, without changing either numerical route or its raw gates.
No CSD2 execution, fit, window/source selection, calculator run, dependency change,
new retained numerical execution or directory retirement follows from this map.
