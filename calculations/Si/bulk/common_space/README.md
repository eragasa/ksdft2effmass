# Bulk-silicon common-space calculations

This directory is the calculation-owned incubation root for bulk-silicon state-space
identification, overlap diagnostics, and future independently verified common-space
studies. It does not define a second reusable Python library and is not part of the
supported `ksdft2effmass` import surface.

## Ownership

The bulk-silicon calculation owns the exact source identities, basis order, geometry,
energy reference, native precision policy, stop conditions, retained-result comparison,
and scientific disposition. Project Koios Simulations owns parsing of native Wannier90
artifacts. Reusable mathematical behavior may move to `python/src/ksdft2effmass/` only
through a separately reviewed migration; this incubation package must not become a
competing permanent source tree.

## Historical Si radial inventory (B1)

From `calculations/Si/bulk/` in the locked environment, run:

```console
python -B -m common_space.diagnostics.pseudopotential_radial_channels
```

`SiliconPseudopotentialRadialChannelVerifier` uses the [native migration](../protocol/path-migrations/native-storage-001/)
for the S1 SCF and C6/C12 NSCF `run/` copies. It requires the [S1 inventory](../simulations/evidence/sssp-1.3.0-pbe-efficiency-qe-7.5-accepted-s1-parent-scf-gamma-k10-c42/external-artifact-inventory.json)
byte count and SHA-256 for each, compares the bytes and checks the two literal
`PP_PSWFC` records (`3S`, `l=0`; `3P`, `l=1`). It reports missing files as
unavailable and identity or inventory discrepancies as rejected, both with
nonzero exit status. The external files are not required by the synthetic tests.

The check supports the [atom-to-bulk design](../protocol/decisions/atom-to-bulk-operator-reduction.md).
It neither interprets radial arrays nor counts nonlocal projectors as orbitals.
Matching files do not identify an `s*` state or establish a common basis. This
check is independent of the CSD producer and verifier; it writes no evidence.

## Current package

- [`diagnostics/`](diagnostics/) contains the CSD0/CSD1 producer used to authenticate
  the adopted C6-B20-W21 source meaning and reconstruct the blocked S110 rank gate.
  Its [retained checkpoint](../reduction/common-space/rank-diagnosis/) includes the complete
  216-point field and an exhaustive geometric construction-index inventory.

- [Synthetic diamond symmetry reconstruction](diagnostics/symmetry/README.md)
  tests the plane-wave action, metric and subspace closure. Two synthetic overlaps
  of rank one illustrate why the rank alone does not identify a sector mismatch.
  This method has not been applied to the native silicon wavefunctions.

- [`verification/`](verification/) contains declared native-byte correlation through
  shared provider parsers, independently reconstructed exact overlaps, rational
  Gram-rank enclosures, conditional native/parse error propagation, direction and
  unitary controls, complete-grid composition, separate numerical artifacts, and later
  producer comparison. Reviewed source assertions and producer prerequisites must be
  supplied externally; matching declarations alone do not substantiate them. Only
  synthetic tests and the separately authorized [retained CSD1-V run](../reduction/common-space/independent-verification/)
  have exercised its verification/correlation. An authenticated adapter consumes
  the producer's original reconstruction result after independent computation. It does
  not manufacture completed point-inventory evidence or source review. Higher arithmetic
  precision is a conditional follow-up to unresolved arithmetic or route disagreement,
  not a routine prerequisite when existing bounds and agreement are decisive.

The source review/adoption and actual producer/inventory/completion evidence are now
retained. The complete verifier bundle and independent numerical reconstruction now
pass all-point producer correlation under the declared contract. The geometric index
inventory still does not supply electronic symmetry actions; CSD2 remains unrun.
No symmetry attribution, scientific disposition, fit, or calculator execution is supplied
by these numerical software checks.
