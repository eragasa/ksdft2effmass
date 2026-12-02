# Moving the shared input records

The folder was subsequently renamed from `protocol/source/` to
`protocol/input-records/` to make clear that it holds input descriptions, not
program source code. The [rename record](input-records-rename.json) connects the
two names without changing any of the seven files, including the folder README.
The original `migration.json` remains the record of the first move.

Six files moved unchanged from `analysis/wannier-window-remedy/` to
[`protocol/input-records/`](../../input-records/), relative to `calculations/Si/bulk/`.
The old directory is now gone.

These descriptions and reviews belong with the study protocol: both the producer
and the independent checker use them. They are not just window-test results.
KSD still owns the same input checks and scientific decisions; no responsibility
has been transferred to a calculator or mathematics library.

The [file list and checksums](migration.json) show exactly what moved. All six
files keep their original names, sizes and bytes. Earlier review outcomes and
the original decision are unchanged. This is a change of storage location, not
approval of different data or a new model.

The independent checker's file location and current commands/links now point to
`protocol/input-records/`. Its expected checksum, size, source identifiers and numerical
settings have not changed. The producer already accepts an explicit file path;
its maintained commands now supply the new one. Tests compare the adapted checker
with the original preserved source, allowing only the specifically checked
location changes.

Old paths inside the six preserved documents, original decisions, calculation
records, manuscript and earlier move records remain historical statements. They
are not rewritten just to make their links look current. The new folder's README
provides current links, and this map connects the original paths to identical
files at their new locations. No shortcut, copied package, dual read or fallback
is provided at the old path.

Pre-change checker/test/navigation source is kept under `preserved-source/` so
the earlier records' checksums can still be understood. These are maintained-source
snapshots, not a claim that those versions performed another calculation.

Only file-preservation checks, software tests and read-only input authentication
are part of this step. No real-source overlap, rank calculation, fit, window
selection or calculator run is performed. Native data and software installations
stay where they are. Nothing has been committed or pushed.
