# Moving the 408-point comparison

The saved comparison moved from
`analysis/c6-b20-w21-revealed-408-development/` to
[`evaluation/development-parent-comparison/`](../../../evaluation/development-parent-comparison/),
relative to `calculations/Si/bulk/`. The old directory is gone.

All five original files keep their bytes and checksums. The original README is
preserved under `preserved-source/README.md.txt`; the new current README provides
navigation without changing the historical account or its run command. Both the
earlier result and corrected result remain, along with the explanation of the
correction. No execution record was invented or overwritten.

The support-design, calculation-series and locality-comparison scripts now use
the new result location. The support-evaluation and series scripts also check older
program versions: they now read preserved exact originals rather than mistake
location-updated code for the historical implementation. Expected checksums remain
unchanged. The four affected scripts are preserved here before adaptation; tests
compare their complete parsed code and allow only the listed location changes.
Calculations, settings and scientific rules are unchanged. The original S40 calculation script itself did
not change, and its repository-relative paths retain the same folder depth.

The [file and code-change list](migration.json) records the move. Earlier design
files, series plans and saved locality-comparison results/source snapshots keep
their original paths and hashes. They describe their original executions, not
current filesystem navigation. The current locality-comparison README explains
that its maintained code has an unexecuted path update.

Checks read only saved files and source text. The numerical comparison, preparation
scripts and real-data locality calculation were not run. Software tests may use
artificial examples; those are not a replay of the silicon result.

Only the already revealed 408-point development evidence is involved. The separate
402-point validation values remain unobserved. No new fit, window, source model,
threshold, calculator run or scientific acceptance follows from this move.
Nothing was committed or pushed.
