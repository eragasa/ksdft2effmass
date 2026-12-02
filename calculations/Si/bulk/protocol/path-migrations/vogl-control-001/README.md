# Moving the Vogl reference model

The eight-file package moved from `analysis/controls/vogl-sp3s-star/` to
[`controls/vogl-sp3s-star/`](../../../controls/vogl-sp3s-star/), relative to
`calculations/Si/bulk/`. All eight files are unchanged, including the model code,
parameter table, source notes and tests. The old `analysis/controls/` directory
is gone; no copy or shortcut remains there.

The [file list and checksums](migration.json) record the exact move. Internal
imports and table paths are relative to the package and needed no code changes.
Current navigation and the report index now use the new folder.

This remains the same empirical reference model, not a newly fitted model or a
DFT/Wannier calculation. No parameters, equations, units, basis conventions,
test values or scientific conclusions changed. Software tests check the model's
existing behaviour; they do not establish physical validation.

Generated Python bytecode was left out of the maintained package move. No native
calculation data, software installation, original worktree or protected branch
was moved or modified. Nothing was committed or pushed.
