# Can the retained C6 wavefunctions support a symmetry diagnosis?

**Not ready for native reconstruction.** The saved coefficients and plane-wave
labels are available. The missing evidence is a qualified action on the electronic
states in the ultrasoft metric, with errors small enough to distinguish symmetry
sectors. Neither closure of the label set nor agreement of energies supplies it.

This readiness assessment follows the [B4 assessment](../../controls/orbital-evidence.md)
and the [independent rank verification](independent-verification/README.md).
It is not a CSD2 execution, input authorization or change to the producer record.
The [hopping-first protocol](../../research-protocol/controlled-reduction-protocol-hopping-first.tex)
requires a stop on insufficient data. Keep `INSUFFICIENT_RETAINED_SYMMETRY_DATA`
and `blocked-orbital-alignment-rank-deficient-no-fit`. CSD3 and dependent work
remain blocked. No successor, window, native tolerance or fit is selected.

## Fixed question and input chain

At each of the two deficient indices, do the **actual** projected trials and
retained space carry compatible little-group representations? If not, does the
mismatch force the observed loss? Keep the answers separate at Γ and index 12.
The [window findings](window-diagnostics/findings.md) already limit what a change
of frame inside the Γ window could achieve. They do not identify an irrep.

Use the [adopted S30 association](../../protocol/decisions/s30-state-identification.md)
only on its declared construction indices. The historical S1 scalar, non-SOC
source has 20 parent bands and ten retained columns. S105 retains all 383
representatives, $H_T=H_W$, in the native Wannier order, positive translation
phase, eV and unchanged energy zero. Keep the executed QE geometry separate
from nominal S30 geometry. Do not consult withheld values or confirmation geometry.

The following SHA-256 bindings identify the starting records at KSD
`bdc83d9b837bc438eb7c105896b679d12e12f955`. Follow the
[native storage map](../../protocol/path-migrations/native-storage-001/README.md)
only. Recheck every consumed file's size and digest before decoding; a manifest
match alone is not a payload check.

| Record | SHA-256 |
|---|---|
| [Source assertion](../../protocol/input-records/source-state-assertions.json) | `c01997f800728dfb7ac1925e8719af22033d4437949c72a3294850dd87a3add3` |
| [SCF state supplied to NSCF](../../simulations/evidence/sssp-1.3.0-pbe-efficiency-qe-7.5-accepted-s1-wannier-nscf-6x6x6-b20-david-c6-b20/result/parent-saved-state-manifest.json) | `2b80acf2bc53dcbc5c667d50c4747036704a640c86cdf5902a98e998e21aefb9` |
| [NSCF state supplied to converter](../../simulations/evidence/sssp-1.3.0-pbe-efficiency-qe-7.5-accepted-s1-pw2wannier90-c6-b20-w21-aiida-precise/result/parent-saved-state-manifest.json) | `24ee9d483141ab54d099bc6e6403d0da46108cc7a30c5b019992da3a1d7ef3ac` |
| [Converter result](../../simulations/evidence/sssp-1.3.0-pbe-efficiency-qe-7.5-accepted-s1-pw2wannier90-c6-b20-w21-aiida-precise/result/converter-result.json) | `b8cc1b5df05fdda09fbbad13374635aed08aa630d11b16d554010f12ed8ed37a` |
| [Localization inputs](../../simulations/evidence/wannier-localization/run-001/input/localization-input-manifest.json) | `523515dffc883abf1bc0ff3e1427eea13e85a12774a5ce2040e3dd43c396568e` |
| [Geometric inventory](rank-diagnosis/executions/csd1-run-001/point-inventory.json) | `fd23080496ee077e967631a1cf4258301f4efc41d045557a03365d8bcaed19c7` |
| [CSD1-V correlation](independent-verification/executions/csd1v-run-002/producer-correlation.json) | `c1979a548d41ddb3de81e398d5317972029d47fab1c6d30dae1d2405295b5d72` |

## What the read-only inspection established

The two NSCF saved-state copies matched all 219 identities each: XML, density,
UPF and 216 wavefunction files. These are **438 checks, not independent states**.
The SCF comparison covered its XML, density and UPF, not its wavefunctions.
The [converter and localization lineage](../../protocol/input-records/source-associations.md)
links AMN, MMN, EIG and NNKP to the localization inputs and the U and U_dis
outputs. Neither inspected external inventory listed a `.dmn` or `.sym` file.

The NSCF files had little-endian Fortran sequential records with four-byte
lengths at both ends. For this occurrence the records contain the point header,
dimensions, three reciprocal vectors, Miller triples, then 20 scalar complex128
band vectors. The 216 files contained 4,320 finite, nonempty vectors. This was
an exploratory format check, not an admitted provider reader. In particular,
`ngw` is **not** the packed row count. Use `igwx` after correlating it with
QEXSD `npw`, band length and the ordered Miller list. The binary wavevectors
and reciprocal vectors are in inverse bohr; scale the corresponding XML
coordinates by $2\pi/\mathrm{alat}$ before comparing.

| Zero-based index | NSCF file | `ngw` | `igwx` | Geometric operation IDs preserving the Miller set |
|---|---|---:|---:|---|
| 0 (Γ) | `wfc1.dat` | 1243 | 1243 | 0–47 |
| 12 (grid label `(0,1/3,0)`) | `wfc13.dat` | 1440 | 1272 | 7, 12, 23, 28, 34, 42 |

All 54 candidate maps permuted the corresponding labels with zero reciprocal
wrap. The SCF XML listed 48 crystal operations. Its direct rotations, translations
and atom permutations matched the geometric inventory after accounting for the
QE convention: in column coordinates the active map is $x\mapsto s^T x-f_t$,
where $s$ is the Fortran matrix and $f_t$ is the stored fractional translation.
For 24 operations the resulting shift is $(1,1,1)/4$. The
[NSCF XML](../../simulations/evidence/sssp-1.3.0-pbe-efficiency-qe-7.5-accepted-s1-wannier-nscf-6x6x6-b20-david-c6-b20/result/data-file-schema.xml)
has `nosym=true`, `noinv=true`, one crystal operation (identity) and 47 further
lattice rotations. The dense FFT grids differ (SCF 48³, NSCF 45³); both smooth
grids are 32³. Do not copy SCF symmetry flags onto the NSCF states or assume a
quarter translation is a dense-grid permutation. These observations establish
neither a broken symmetry nor an electronic representation.

## Required before a native attempt

1. **Provider qualification.** Project Koios Simulations owns native decoding.
   Bind provider revision, module identities, format and build assumptions.
   Reject unsupported byte order, marker width, truncation, extra records,
   wrong point/spin/scale, duplicate Miller labels and mismatched band order.
   Verify coefficient order and complex phase against an independent reference,
   not just an energy table. The existing saved-state inventory is not this test.
2. **Physical metric.** Require a reviewed source for applying
   $S=I+\sum_a\beta_a Q_a\beta_a^\dagger$ in that same coefficient order.
   Bind the historical UPF, radial and angular conventions, site phases,
   normalization, interpolation and zero-transfer augmentation. The file uses
   `q_with_l=T`; its six radial beta projectors are not six plane-wave columns.
   Check a nontrivial metric action against a qualified QE reference, positivity,
   $\Psi^\dagger S\Psi\simeq I$ and $U_g^\dagger S U_g\simeq S$. A Euclidean
   dot product, a guessed metric fitted to the 20 states, or an identity-only
   check cannot qualify this step. KSD must not reimplement QE projector generation.
3. **Operation and frame correlation.** For each candidate verify the physical
   point association, active direction, reciprocal shift, atom map and phases
   independently. In fractional coordinates, for $g=(M,t)$, $Q=M^{-T}$ and
   $w=Qq-q\in\mathbb Z^3$, send Miller label $m$ to $m'=Qm+w$ with phase
   $\exp[-2\pi i(q+m')\cdot t]$ for positive-exponent plane waves. Do not snap
   native coordinates to a rational test grid. Verify covariance with the parent
   Hamiltonian on the stated domain and bound leakage beyond the 20-band cutoff.
   Check group products including lattice-translation phases. Failure of the
   parent restriction is not a trial-sector mismatch.
4. **Independent subspace actions.** With the reviewed packing and hybrid change
   of basis, use $C=AT^\dagger$ and $W=U_{\rm dis}U$. Check closure of $\Psi C$
   and $\Psi W$ in the ambient metric before accepting either restriction. If a
   trial QR is used, return the action to raw coordinates and check preservation
   of $C^\dagger C$. Keep the two radial channels distinct. Neither action may be
   inferred from $B=W^\dagger C$. AMN already includes the ultrasoft overlap;
   do not insert $S$ a second time. Check $D_W(g)^\dagger B D_C(g)=B$ and
   invariance under correlated parent gauge changes.
5. **Attribution.** Authenticate the character convention and the appropriate
   group or factor system. Check projector idempotence, metric orthogonality,
   completeness and representation residuals. Compare sector multiplicities,
   off-sector leakage and within-sector ranks. For an exact intertwiner, a sector
   of irrep dimension $d$ with multiplicities $m_C,m_W$ contributes at most
   $d\min(m_C,m_W)$ to the rank. Equal multiplicities do not prove full overlap.
   Distinguish a forced deficit from a numerically unresolved direction; connect
   any claimed deficit to the CSD1-V direction under its input uncertainties.

### Why a converter switch alone is insufficient

The QE 7.5 reference `PP/src/pw2wannier90.f90` defaults `write_dmn` to false.
In `compute_dmn` the same-center trial check uses angular overlaps without a
radial selector. At identity each of the four normalized hybrids has angular
$s$ coefficient $1/2$. Adding a second radial $s$ as just its angular function
therefore gives squared row norms $1+1/4$ for each hybrid and $1+4/4$ for the
extra $s$, rather than one. This predicts rejection by that reference check,
not an observed converter failure. Its band-matrix path separately includes
ultrasoft augmentation. Do not substitute the trial angular block for the
projected electronic action or rerun the converter as a diagnostic shortcut.

Reference locations in the inspected QE 7.5 source, not build attestations:
`PW/src/pw_restart_new.f90:1027–1031`, `Modules/io_base.f90:101–190` (file layout);
`PW/src/symm_base.f90:530–575`, `Modules/qexsd_init.f90:304–320` (geometry);
`PW/src/s_psi.f90:239–295`, `upflib/init_us_1.f90:229–245`,
`upflib/qvan2.f90:170–210` (metric); `PP/src/pw2wannier90.f90:2351–2374,2515–2637,7332–7337`
(trial and band paths). The [source dossier](../../protocol/input-records/source-associations.md)
binds the inspected converter source digest.

## Stop and review conditions

Before execution, freeze a point-by-operation input manifest, provider and
independent reference implementations, residual definitions, uncertainty budgets
and decision intervals. Separate coordinate, cutoff, solver, metric, native
serialization and floating-point effects. Neither a synthetic tolerance nor the
unchanged raw rank threshold `5.890206739032098e-7` is a symmetry tolerance.
No such native error budget or qualified metric action is supplied here.

For a separately authorized run, retain compact input identities, operation and
frame conventions, per-point residual bounds, failed checks and independent
correlation. Report a supported mismatch or supported absence only if the full
checks resolve the question at that point. Missing actions, failed closure or
ambiguous margins stop attribution. Preserve the original S110 failure in every
case. Any native reconstruction, calculator occurrence or change of scientific
settings needs its own review and authorization.
