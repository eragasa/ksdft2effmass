# Computational environment: retained observations and proposed locations

These notes preserve the operational detail removed from the first chapter's
scientific narrative. The observations below belong to the **25 November 2026
inspection**, not a new inspection or a statement about today's filesystem.
The [former chapter](editorial-history/first-chapter-before-scientific-rewrite.tex.txt)
is retained verbatim, including its source-time migration statements. It is not
compiled into the reader and is not a current relocation plan.

## Dated observations

| Item | Observation retained from that inspection |
|---|---|
| Proposed QE root `~/qe/` | Absent; no installation at this target established. |
| Proposed workspace `~/projectkoios/ksdft2effmass/Si/bulk/` | Absent. |
| Existing QE source checkout `~/projects/q-e-qe-7.5/` | Present; the directory name does not authenticate a build. |
| Existing Wannier90 tree `~/projects/wannier90-3.1.0/` | Present; presence is not a localization run. |
| Native silicon store `~/projects/ksdft2effmass/Si/bulk/` | Present; not migrated to the proposed workspace. |
| Inherited `PATH` lookup | `pw.x` and `pw2wannier90.x` not found; `wannier90.x` resolved to `~/.local/bin/wannier90.x`. No native program executed. |

The inspected interpreter was
`~/worktrees/ksdft2effmass-silicon-main-package-0matampv/python/.venv/bin/python`.
Its reported Python version was **3.14.6**. Installed distribution metadata gave:

| Distribution | Reported version |
|---|---|
| `numpy` | `2.5.1` |
| `scipy` | `1.18.0` |
| `projectkoios-physkit` | `0.1.3.dev0` |
| `projectkoios-optimization` | `0.1.0.dev0` |
| `projectkoios-simulations` | `0.1.0.dev0` |

These versions are inherited observations, not newly authenticated consumed-module
identities. Absence from one `PATH` does not establish machine-wide absence.
No executable authentication, calculation, installation or environment change
was performed for this rewrite. Dependency declarations and lock remain
`python/pyproject.toml` and `python/uv.lock` at the repository root.

## Proposed organization, not an instantiated workspace

The former chapter proposed the following scientific roles beneath
`~/projectkoios/ksdft2effmass/Si/bulk/`:

- `parent/`: structure, convergence, self-consistency and band calculations;
- `wannier/`: construction grid, preprocessing, interface conversion and localization;
- `reduction/`: admitted common-space identification and separately selected reductions;
- `evaluation/`: comparisons distinct from model construction;
- `reports/`: exposition, not a replacement owner for numerical evidence.

`~/qe/` remains a proposed software root. A target Wannier90 installation and
maintained Python-environment location are not selected here. The older
`parent-source/` and `wannier-source/` migration spellings are not silently
reconciled with `parent/` and `wannier/`. These are unresolved naming/location
choices, not competing scientific definitions or permission to move files.

Software installations, the version-controlled calculation owner
`calculations/Si/bulk/`, and native execution workspaces have different purposes.
Reusable Python remains under its established package/dependency owner. Large
wavefunction, density, restart and scratch files do not belong in Git.
For a QE input with `outdir = './tmp/'`, that directory is relative to the
particular run directory, not the operating system's global temporary directory.

## Maintained location records

Use [the protocol navigation](README.md), the bulk owner's `README.md` and
[path-migration receipts](path-migrations/) for maintained locations. The former
chapter's statements that some repository families still awaited migration are
historical; they do not undo later recorded moves. No software installation,
native-store relocation, history rewriting or original-worktree cleanup follows
from this editorial rewrite.

A path identifies a storage location, not scientific eligibility. Inputs,
software identities, basis/gauge/metric conventions, units, geometry and energy
reference remain necessary to interpret an operator. Preserving bytes during a
move is not a new calculation, numerical reconstruction or physical validation.
