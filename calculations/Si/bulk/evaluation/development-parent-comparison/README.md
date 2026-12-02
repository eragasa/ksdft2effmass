# Comparison with the revealed DFT data

This folder holds the existing comparison with the **408 already revealed DFT
points**. It does not contain or use the separate, still-unobserved 402-point
validation values. No new comparison was run during the move.

## Saved files

- `development-result.json`: the corrected development result;
- `development-result-initial-linear-gate-disposition.json`: the earlier result,
  kept separately rather than overwritten;
- `hidden-oracle-role-correction.md`: the explanation of the correction;
- `run_analysis.py`: the unchanged calculation script;
- `preserved-source/README.md.txt`: the complete original explanation, numerical
  results, limitations and historical run command, kept unchanged.

The saved comparison failed the stated development targets for the gap and most
mass comparisons. It is not approval of a reduced model or permission to change
windows, thresholds or calculation settings. The full original account is in the
preserved README; moving the folder does not change its scientific meaning.

## Input files

The original point list, criteria, QE input and associated records are now in
[`inputs/`](inputs/). All eight original files are unchanged. The preparation
and analysis scripts are preserved there as historical source, not new run
commands. The file name `withheld-kpoint-manifest.json` is historical: it lists
the 408 already revealed development points, not the separate 402-point values.

## Current location

The old `analysis/c6-b20-w21-revealed-408-development/` directory is gone. The scripts that read this result now use this folder. Readers that check older
program versions use preserved originals, so their expected checksums still match.
Only file locations changed; numerical code and expected hashes did not.
Previous program versions are kept
with the [move record](../../protocol/path-migrations/parent-comparison-001/README.md).

The calculation script's own relative paths still work because its folder depth
has not changed. That is not approval to rerun it. A new run would require separate
authorization and current input/software records. Do not use the old path in the
preserved run command as though it were the current location.
