# Source-relative band-edge comparisons

This folder contains the saved non-SOC band-edge comparisons for the full
`C6-B20-W21` Wannier Hamiltonian and the frozen `H-shell-05`, `H-shell-10`
and `H-shell-16` reduced models. These are producer-checked development results,
not an independent reconstruction or physical silicon validation. No model was
refitted during this move.

All 60 original files are unchanged, including:

- `request.json`, `result.json` and `plot-data.json`;
- `multiband-result.json`, the degeneracy-aware multiband amendment;
- `figures/`, `figures-v2/` and `figures-v3/`, including the original plots,
  rendering records and correction history;
- `manifest.json` and `executions/`, including the original execution record;
- all seven analysis and plotting scripts;
- [the complete original explanation](preserved-source/README.md.txt), preserved
  separately from this current navigation page.

The source remains scalar-relativistic and non-SOC. In particular, the valence
results describe an orbital manifold, not physical silicon heavy-hole,
light-hole or split-off parameters. The represented Wannier source still fails
its declared DFT-parent gap and mass-adequacy criteria. Preserving its band-edge
features is not evidence that it describes silicon adequately.

The scripts stay together at the same directory depth, so their relative file
lookups required no edits. Their original requests and execution records retain
historical paths; this is not a claim that a new numerical replay has been
prepared or approved. No analysis, fitting or plotting script was rerun.

The independent convention checker now reads the same saved mass result here,
with its original expected checksum. Four TeX documents point to the unchanged
figures. Their pre-edit sources and the exact original checker are preserved in
the [move record](../../protocol/path-migrations/band-edge-001/README.md).
