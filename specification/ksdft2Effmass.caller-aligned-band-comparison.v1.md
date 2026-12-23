# Caller-aligned band comparison specification v1

This diagnostic compares two finite eigenvalue tables already paired by the caller. It does not compute either spectrum or establish their physical comparability.

## Represented inputs

The common index set is the product of a nonempty ordered point sample and a nonempty ordered band selection. Both tables have one row per point and one column per band in exactly the supplied common ordering. Before comparison, the caller establishes the reciprocal-coordinate convention, point and band correspondence including multiplicities and any spin or channel labels, and the common energy reference. Energies are in hartree. Completeness here means every entry in this declared finite table is present; it does not assert that all physical bands have been retained. If the caller pairs bands by sorted energy, the result concerns the ordered energies, not eigenstate tracking through crossings or degeneracies.

The comparator checks the declared system, fixed-density-band workflow, path topology, counts, coordinate convention, grid, energy unit, energy-reference alignment and pseudopotential alignment identities, and the stated absolute lattice and cutoff tolerances. The identities are caller declarations, not independently authenticated correspondence. No reordering, interpolation, unit conversion, band tracking, or reference shifting is performed.

## Exact diagnostic and runtime boundary

For exact entries $L_{kn}$ and $R_{kn}$ on the specified common index set, define

$$d_{\max} = \max_{k,n} |L_{kn} - R_{kn}|.$$

For a finite nonnegative tolerance $\tau$, $d_{\max}\le\tau$ holds exactly when every paired absolute difference is at most $\tau$. A common reindexing of both tables preserves the maximum; independently permuting either table need not preserve it. These facts do not justify the chosen pairing.

The Python diagnostic uses finite built-in `float` eigenvalues and an explicit finite nonnegative built-in `float` tolerance. It compares the maximum of the floating-point absolute differences to the tolerance, inclusively. If subtraction overflows to a nonfinite value, `execute` raises `ValueError` and returns no diagnostic. Missing spectra or mismatched declarations instead return structured rejection before any subtraction.

The rounded diagnostic is not an enclosure of the exact maximum, a threshold certificate, an error bound for an eigensolver, or evidence of physical alignment or backend agreement. It has no public persistence or wire contract. The exact synthetic oracle `NV-BAND-COMPARISON-001` checks only one finite `0.25 Ha` boundary case.
