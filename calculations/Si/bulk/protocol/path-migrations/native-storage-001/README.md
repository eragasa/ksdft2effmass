# Native silicon storage path migration 001

## Scope

The operator authorized moving the existing native silicon occurrence directories
from `~/projects/ksdft2effmass/<occurrence>/` to
`~/projects/ksdft2effmass/Si/bulk/<occurrence>/`.

This is **storage relocation only**: 41 occurrence directories, 7,870 regular files,
4,345,841,066 bytes. Occurrence names and all contained paths/bytes are preserved.
The shared `~/projects/ksdft2effmass/structures/` catalog is excluded. This does not
select a new scientific family layout or rename occurrences.

`migration.json` remains the frozen **planned** contract, not a rewritten
completion claim. The later [application receipt](application-receipt.json)
records the completed move and authentication of every payload's size, SHA-256,
mode and modification time. All 41 old occurrence paths are absent; no
compatibility aliases were created.
Its per-occurrence inventory digests bind ordered triples
`(relative_to_occurrence, byte_size, sha256)` serialized as compact JSON UTF-8,
with ASCII escaping and separators `(',', ':')`. The full pre-move inventory is
retained in the local audit identified by that record's source-inventory digest;
it contains no copied scientific payloads. Neither this local native store nor the
working audit is an immutable publication deposit.

## Historical identity versus current storage

Frozen manifests, input/output files, protocols, retained calculation records and
`.pi/checkpoints/` retain their exact bytes, including historical absolute paths.
Those paths identify their original execution environment. They must not be
silently rewritten merely to make them look current.

`common_space/native_storage.py` consumes the exact hash-pinned migration policy
and maps only its 41 declared occurrences to the single canonical store. The
current producer's source-file resolver and verifier's input-loading adapter use
that policy. There is no old-path probe, dual-read rule, symlink alias or source
substitution. Expected file names, byte sizes and SHA-256 digests remain mandatory.
Shared catalog and unrelated repository paths are not relocated.

The as-run producer module and verifier adapter are preserved byte-for-byte under
`as-run-source/`, with identities in `as-run-source-identities.json`. The historical
verifier-adapter hash test now authenticates its preserved source, not a changed
live adapter. Verification numerical kernels and retained results are unchanged.
The shared relocation component performs storage routing only, not producer or
verifier numerical work.

## Replay and execution boundaries

Use the migration-aware candidate checkout for current common-space input checks.
Earlier checkouts are not automatically compatible with the new native paths.
The window-remedy reproduction action already accepts explicit `--amn`, `--gauge`,
`--disentanglement` and `--eig` paths: use the canonical locations with the same
bound identities. Its `--check-only` mode authenticates checkpoint records, not a
numerical replay or a new physical validation.

Historical `prepare_*.py`, `run_*.py`, preflight JSON, and source requests elsewhere
retain their original paths and authorization chronology. They are not newly
qualified executable plans for the relocated store. Any future native execution
needs a fresh preflight/current location binding and separate human authority;
do not recreate an old directory or add a compatibility symlink to make a stale
plan run. Any new retained numerical producer/verifier execution also needs its
current implementation and relocation-policy provenance recorded and reviewed;
this storage migration does not adopt a new numerical run contract.

No QE/Wannier90 calculation, numerical replay, fit, CSD2 matrix reconstruction,
scientific-setting change, source replacement or gate relaxation is authorized or
performed by the storage migration. Confirmation values are not inspected.
