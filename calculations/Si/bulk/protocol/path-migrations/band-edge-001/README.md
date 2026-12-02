# Moving the saved band-edge comparisons

All 60 original files moved from
`analysis/c6-b20-w21-wannier-only-comprehensive-band-edge/` to
[`evaluation/source-relative-band-edge/`](../../../evaluation/source-relative-band-edge/),
relative to `calculations/Si/bulk/`. Every original byte and checksum is unchanged.
The original README is at `preserved-source/README.md.txt` in the new folder;
its replacement provides current navigation. The old directory is gone.

The [file map](migration.json) records every old and current location and checksum,
including the three figure versions, rendering amendments, multiband result,
six scripts, manifest and execution record. Historical paths inside these
saved files remain historical; they are not rewritten as if the original runs
used today's layout. The folder depth is unchanged, so its scripts need no edits.

The current independent convention checker changes only its mass-result location.
Its exact original source is retained here under `preserved-source/`, and its
old manifest continues to authenticate those exact original bytes. The expected
mass-result checksum has not changed. A complete AST comparison checks that the
current checker differs only in that one location.

Four TeX sources now use the new figure paths. Their complete pre-edit sources
are retained here, too. Tests compare their complete text after reversing only
the listed path substitutions, including the manuscript's displayed data location.
No equations, values, captions, conclusions or references were changed.

No numerical analysis, fitting, plot generation, QE or Wannier90 execution took
place. Building documents with existing plots is not recalculating their data.
No access to the separate 402-point validation values, new scientific decision,
commit, push or publication followed from this move.
