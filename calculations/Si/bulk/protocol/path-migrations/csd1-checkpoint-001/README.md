# CSD1 checkpoint: first applied repository-family rehome

The retained producer checkpoint has moved from
`analysis/common-space-producer/` into
`reduction/common-space/rank-diagnosis/`, relative to `calculations/Si/bulk/`.
This is an applied, bounded data-location change, not another proposed hierarchy.

```text
reduction/common-space/rank-diagnosis/
|-- README.md
|-- executions/
|   `-- csd1-run-001/
|       |-- result.json
|       |-- point-inventory.json
|       |-- producer-completion.json
|       |-- manifest.json
|       `-- human-readable-summary.txt
`-- tests/
    `-- test__CommonSpaceProducerCheckpoint.py
```

## Preserved evidence

All five retained output files retain their original bytes, names, sizes and
SHA-256 digests. The directory label `csd1-run-001` is a storage label for the
original run-001 records; it creates no new execution identity, outcome or causal
claim. No `execution.json`, result, rank diagnosis or completion record was
manufactured or recomputed.

The original README and test source are preserved under `preserved-source/` before
their location-specific navigation/test updates. The pre-rehome live verifier
adapter is preserved there as a maintained-source snapshot, not newly asserted
as-run code. The older original adapter snapshot under native storage migration
001 remains untouched.

The [per-file migration record](migration.json) binds old and new locations,
identifies frozen payloads and distinguishes them from updated navigation/test
files. It also records explicit immutable-history dispositions for original
locators in the producer transcript, retained validation report, reviewed
manuscript and old source snapshots. Those historical bytes are not rewritten to
pretend they were generated at the new location. Their recorded repository
revisions and this location map provide their interpretation; no old-path probe,
compatibility directory, symlink or duplicate live package is provided.

## Live code and remaining scope

The independent verifier adapter now reads the canonical producer directory
explicitly. Its numerical kernels are unchanged. The producer's existing
implementation, request and entrypoint remain where they were; this tranche does
not extract reusable mathematics or move the independent-verification/window
families. Original and subsequent checkpoints remain separate evidence.

The current family README and maintained navigation links use the new owner.
The old producer directory is absent from this checkout. Generated test bytecode
was excluded from the maintained migration, not mixed into retained evidence.

No new numerical run contract or scientific admission follows from the rehome.
Rank failures, thresholds, source assertions, withheld-data roles and all
scientific continuation gates retain their existing meanings. Software checks
and read-only source authentication do not constitute a new rank reconstruction,
CSD2 diagnosis, fit, calculator execution or physical validation.

This is an uncommitted consolidation-checkout change. No original worktree or
`main` was synchronized, reset, committed, pushed or removed. Native calculation
data and QE/Wannier90 installations were not relocated in this tranche.
