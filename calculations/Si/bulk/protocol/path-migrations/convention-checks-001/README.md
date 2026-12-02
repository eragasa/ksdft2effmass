# Moving the independent convention checks

Five original files moved from
`analysis/c6-b20-w21-independent-convention-audit/` to
[`evaluation/independent-convention-verification/`](../../../evaluation/independent-convention-verification/),
relative to `calculations/Si/bulk/`. All five keep their original bytes and
checksums. The old directory is gone; no shortcut or fallback remains.

The original manifest includes the old README's checksum. That README is therefore
preserved as `preserved-source/README.md.txt`, not rewritten to change its old run
command. A separate current README provides navigation and explains the limits
of the saved checks. The calculation script, saved result, conversion ledger and
manifest are unchanged.

The [file list and checksums](migration.json) connect each old path to its current
location. Paths inside the saved manifest/result, original instructions and
published referee response retain their historical meaning. Their recorded
repository revisions and this map identify the same bytes; no published response
was edited to pretend it originally used the new directory.

The old and new package directories have equal depth. The unchanged script still
finds the repository through `ROOT.parents[4]`, and its two input files remain at
their existing analysis paths. Software tests check the original manifest, saved
file identities and those input hashes without running the numerical audit.

This move does not establish a full independent reconstruction of the silicon
Hamiltonian. No mass values, displacement records, numerical thresholds or
scientific claims were changed. A new numerical run needs separate approval and
current source/provenance preparation. Nothing was committed or pushed.
