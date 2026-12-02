# Independent convention checks

This folder contains the existing checks of the reported effective-mass formulas
and the conversion between cyclic and ordinary displacement lists. It checks
conventions and saved inventories, not the complete silicon Hamiltonian.

## Files

- `result.json`: the original check results.
- `conversion-ledger.json`: the original displacement-conversion list.
- `manifest.json`: the original file names, sizes and checksums.
- `run_audit.py`: the current checker; only the location of its saved mass input changed.
  The exact original checker is preserved in the
  [band-edge move record](../../protocol/path-migrations/band-edge-001/README.md).
- [Original instructions](preserved-source/README.md.txt): the original README,
  kept unchanged because its checksum is included in the manifest.
- `tests/`: file-integrity and input-location checks; these do not rerun the audit.

All five original files keep their exact contents, including the original checker
now preserved separately from its location-adapted current version. This README is current
navigation, not a replacement for the manifest-bound original instructions.
The [move record](../../protocol/path-migrations/convention-checks-001/README.md)
connects the old and current paths. Historical paths in the saved manifest,
results and publication response remain historical statements.

## What has not changed

The script still reads the same two saved mass and gauge result files and checks
their recorded hashes. Moving this checker initially required no code edits.
The later band-edge move changed only its mass-result location; a complete source
comparison checks that the rest of the program is unchanged. No formulas, units,
tolerances, values or outcomes were changed or recomputed during either move.

The original limits still apply: this is not an independent reconstruction of
the Hamiltonian fields, Fourier coefficients, removed-mode power, support errors,
valleys or band-edge calculations. It does not approve a new model or establish
physical validation.

No numerical audit was rerun. A future run needs separate approval, current
software/input records and a fresh output folder. Use the current script location
rather than the old path printed in the preserved instructions.
