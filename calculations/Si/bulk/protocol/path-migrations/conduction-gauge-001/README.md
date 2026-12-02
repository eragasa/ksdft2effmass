# Moving the saved conduction-gauge comparison

All three original files moved from `analysis/conduction-frozen-gauge-sensitivity/`
to [`evaluation/conduction-gauge-sensitivity/`](../../../evaluation/conduction-gauge-sensitivity/),
relative to `calculations/Si/bulk/`. Every original byte and checksum is unchanged.
The original README is now `preserved-source/README.md.txt` inside the new folder;
a separate current README explains the location. The old folder is gone.

The [file map](migration.json) lists the original and current paths, sizes and
SHA-256 hashes. Both blocked-operator identities, the original source hash checks,
all saved findings and the historical scientific disposition remain unchanged.
Neither operator has become an accepted Hamiltonian or a validated silicon model.

This destination keeps a saved comparison beside the other evaluations. It
replaces the earlier proposed location inside localization execution records;
no actual localization records or native calculation data were moved.

The folder depth is unchanged, so the original `BULK = ROOT.parents[1]` still
resolves to the same study folder. The program and its fixed input identities
are unchanged. Maintained links now point to the new folder. Historical paths
inside original saved files have not been rewritten.

Checks authenticate the three moved files without importing or executing the
analysis program, parsing matrices, or calculating spectra, curvature or locality.
The four input identities are unchanged: one compact structure file is present
in the repository, while EIG and the two HR files are external. Portable software
tests check the exact input inventories and hashes; the separate move audit
checked all three native files at the locations bound by the existing native
storage policy. Their sizes and hashes matched without parsing their contents.
See [input bindings](input-bindings.json).

The first input check incorrectly assumed these three native files were in the
compact repository folders. That failed attempt is retained in the move audit.
No expected hash was changed, no input was substituted, and no missing-file skip
or old-path fallback was added. The unchanged historical program still names the
old compact paths and needs separately checked I/O adaptation before any replay.
This move does not claim replay readiness. They establish file identity and software layout,
not numerical reconstruction, physical validation or fresh independent review.
No QE or Wannier90 execution, access to the separate 402-point validation values,
scientific selection, commit or push took place.
