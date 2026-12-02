# Shared input records

These files describe the silicon data used by the study and preserve the reviews
of those descriptions. They belong with the study protocol because both the
producer and the independent checker use them; they are not just window-test
results. Their contents have not changed during the move.

| File | What it contains |
|---|---|
| [source-state-assertions.json](source-state-assertions.json) | The existing machine-readable input description used by the checks. |
| [source-associations.md](source-associations.md) | The earlier account of how the retained data sets relate. |
| [source-association-review.md](source-association-review.md) | Review of that earlier account, including its unresolved points. |
| [s30-state-space-identification.md](s30-state-space-identification.md) | The full description of the retained model and its connection to the native data. |
| [s30-state-identification-review.md](s30-state-identification-review.md) | Review of that fuller description, within its stated limits. |
| [source-admission-preflight.md](source-admission-preflight.md) | The earlier check that stopped while required evidence was still missing. |

The [original decision](../decisions/s30-state-identification.md) remains unchanged.
Moving these files does not approve new inputs, change a threshold, select a new
model or permit another calculation. Earlier reviews keep their original scope
and outcomes.

The code and current navigation now read these files directly from this folder.
The old `analysis/wannier-window-remedy/` directory has been removed; there is no
copy, shortcut or fallback there.

The [move record](../path-migrations/source-records-001/README.md) lists the old
and new paths and checksums. Old paths inside the preserved documents and the
original decision refer to their historical locations. Use the links above for
current navigation rather than rewriting the preserved descriptions and reviews.
