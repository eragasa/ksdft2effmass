# Independent-verification family: second applied rehome

The twelve-file family moved from `analysis/common-space-verification/` to
`reduction/common-space/independent-verification/`, relative to
`calculations/Si/bulk/`. The old directory is absent; no alias, symlink or
old-path fallback is provided.

```text
reduction/common-space/independent-verification/
|-- README.md
|-- run_verification.py
|-- executions/
|   |-- csd1v-run-001/   # first comparison failed; four original files
|   `-- csd1v-run-002/   # comparison completed; five original files
`-- tests/
    `-- test__RetainedCommonSpaceVerification.py
```

## Preserved chronology and identities

All nine retained attempt/receipt files preserve their names, sizes and SHA-256
identities: 7,425,214 bytes in total. Both equal-byte independent JSON files are
retained as distinct attempt artifacts, not deduplicated into a fictitious single
execution. The first attempt still has no correlation receipt; the second retains
its independent result and subsequent correlation. The rejected-repeat log remains
a later receipt, not a third numerical execution. No new execution record was
invented and no failed attempt was promoted.

The [per-file location record](migration.json) binds original and current storage.
Original paths within immutable logs, manifests, source snapshots and earlier
migration records retain their historical meaning. The native-storage migration's
original as-run adapter remains at its original preserved-source location.
Pre-rehome maintained adapter, tests and navigation are preserved here under
`preserved-source/`; these are source snapshots, not newly asserted as-run code.
The producer README snapshot also preserves the navigation bytes bound by the
preceding CSD1 migration record.

The retained window-diagnostic `validation.md` and reviewed monograph Appendix M
also keep their original verification locators verbatim. They describe historical
storage, not current navigation. Their repository revisions and this per-file map
identify the same retained bytes at the new location; no compatibility path is
created to make those historical locators appear current.

## Live adaptation and remaining work

The live adapter changes only its repository-root depth from two parents to three.
Its existing explicit native-storage and producer-checkpoint routing is unchanged.
Tests require that exact depth adjustment and compare the remaining AST against
the original preserved adapter after accounting for the earlier authorized I/O
adaptations. Verifier kernels remain in `common_space/verification/`; their
original manifest-bound identities are still checked. No producer arithmetic is
imported into the independent route.

Maintained links, the adapter command and tests use the canonical location.
Window diagnostics and held reusable implementation remain at their existing
locations. This move does not settle the parent/Wannier family naming or move
native data/software to the proposed external workspace.

Only software/retained-byte checks and read-only input authentication are in scope.
No overlap, Gram, rank, direction or producer correlation is recomputed on the real
retained source. A new retained numerical run still requires separate authority
and current implementation/location-policy provenance. No scientific gate is
closed by this filesystem change; the two rank-nine failures remain.

The consolidation changes are uncommitted. No original worktree, protected branch,
installation or native calculation store is synchronized, reset, removed or moved.
