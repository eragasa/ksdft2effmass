# Moving the saved development inputs

Eight original files moved from `analysis/withheld-parent-validation-preflight/`
to [`evaluation/development-parent-comparison/inputs/`](../../../evaluation/development-parent-comparison/inputs/),
relative to `calculations/Si/bulk/`. All eight files keep their original bytes and
checksums. The old directory is gone.

These are the inputs for the **408 already revealed development points**, not the
separate 402-point validation values. Original file names and numerical settings
remain unchanged. The preparation script, analysis script and original README
are preserved under `preserved-source/` as historical source; they are not offered
as current run commands from those archive paths. No replacement calculation code
was invented.

Four readers now find the unchanged point list at the new location. Two contain
an explicit new path. Two consume older, unchanged request documents: their existing
`source_path` function translates only the exact recorded relative path to this
file's new address. It never probes the old path or tries alternative data, and
the existing hash checks still apply. Tests compare the complete reader source
before and after, allowing only these exact location changes.

The [file list, checksums and source changes](migration.json) connect old and new
locations. Saved requests, results, recommendation files and original source
snapshots keep their historical locators and hashes. Current navigation links to
the new input folder; old locators inside frozen records are interpreted through
this map rather than rewritten.

The previous parent-comparison tests and protocol checks also account explicitly
for this later point-list move when comparing current code with older snapshots.
Their fixed input hashes and arithmetic checks are unchanged.

No input preparation, numerical comparison, plotting or calculator execution was
performed. No new scientific decision or access to the 402-point validation values
followed from the move. Nothing was committed or pushed.
