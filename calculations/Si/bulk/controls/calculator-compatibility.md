# C4 — can a second solver use the same silicon pseudopotential?

**Source assessment only.** JDFTx 1.7.0 is a candidate for an independent
plane-wave comparison, not a qualified replacement for QE. Its reader has a
path for angular-momentum-dependent ultrasoft augmentation. Two limitations
matter before any calculation:

- The explicit `ion-species` command checks the filename extension literally.
  The historical `.UPF` spelling does not select its lowercase `.upf` reader.
- The `BandProjections` dump writes squared magnitudes, not complex amplitudes.
  It cannot determine the [signed Si₂ block](dimer-hopping.md) even if the
  pseudopotential loads and the bands agree.

No UPF was opened for this assessment. Neither solver was built or run. The
compatibility of the exact payload and access to the required trial actions
remain unverified. The first useful comparison would be a neutral unpolarized
pair at the C2 target distance, **not** a bulk fit or an independent atomic
excitation measurement.

## Identity precedes format

Use the [recorded S1 input](c6-c12-provenance/identities.json),
`Si.pbe-n-rrkjus_psl.1.0.0.UPF`, 1,299,382 bytes, SHA-256
`ae3aefd0811f9499dbc4a72f1f9ae02ef4fc7f3568bf6f559b68668719c69e2b`.
The [B1 verifier](../common_space/diagnostics/pseudopotential_radial_channels.py)
checks the identity and literal `3S,3P` inventory, not all nonlocal records or
the behavior of either solver. Retain the [C1](atomic-reference.md) scalar PBE
ultrasoft branch with nonlinear core correction, four valence electrons per Si,
no PAW and no SOC. A different Si file, a converted effective core potential
or the [prospective PseudoDojo baseline](../../../../specification/dft-pseudopotential-library/v1/index.md)
would test a different ionic model.

Source references below are relative to [JDFTx `v1.7.0`, `jdftx/`](https://github.com/shankar1729/jdftx/tree/1f477ccee37aeddd15e3721bba30e46a7585aa01/jdftx)
and [QE `qe-7.5`, repository root](https://github.com/QEF/q-e/tree/770a0b2d12928a67048e2f3da8d10d057e52179e).
The pins identify source text, not executables. The JDFTx manuals for
[species](https://jdftx.org/CommandIonSpecies.html), [boundaries](https://jdftx.org/CommandCoulombInteraction.html)
and [dumps](https://jdftx.org/CommandDump.html) describe the command surface.

`commands/ion_species.cpp:56–105,124–131` splits the last extension before
extracting the species name, checks for a `.pulay` companion and supports
wildcard selection. `electronic/SpeciesInfo.cpp:139–159` tries search prefixes.
The proposed remedy is a **separate, byte-identical** copy named `Si.upf` in
an empty isolated staging area, not renaming the retained file or rewriting
XML. This would require access and staging authority. Resolve the recorded
source only by the [native migration](../protocol/path-migrations/native-storage-001/).
Verify regular files, sizes, hashes, exact copy equality, actual opened paths
and unchanged inputs before and after use. Require explicit paths, no wildcard,
companion or fallback, and record the mapping from original to staged name.
Stop on substitution even if the species label and valence match.

## What the reader does, and what to verify independently

In this section `reader` means [`electronic/SpeciesInfo_readUPF.cpp`](https://github.com/shankar1729/jdftx/blob/1f477ccee37aeddd15e3721bba30e46a7585aa01/jdftx/electronic/SpeciesInfo_readUPF.cpp).

| Source path | Consequence for an exact-file check |
|---|---|
| `reader:129–137,177–243` | Requires a `UPF` root, logs the header functional, rejects the recognized PAW flag, reads the mesh and core density, and skips `PP_RHOATOM`. Check version, flags, finite arrays, field counts and actual exchange-correlation selection independently. Identical starting densities do not follow. |
| `reader:235–275,330–364` | Reads numbered beta projectors and `PP_DIJ`, groups projectors by angular momentum and divides the stored radial beta by radius away from zero. Local and nonlocal potential data undergo Ry-to-Hartree conversion; the local path also separates the Coulomb tail. Compare reconstructed terms in like conventions, not raw arrays. |
| `reader:273–321,365–417` | The angular path tests the literal `q_with_l="T"`. The presence of `PP_Q` enables the augmentation path, but the code computes `Qint` from equal-angular-momentum monopole radial transforms rather than copying the matrix entries. Check complete indexed radial data, small-radius treatment, truncation and quadrature. An empty radial map clears `Qint`; do not accept a norm-conserving fallback. |
| `reader:420–473`, `electronic/SpeciesInfo.cpp:476–512` | The code imports `PP_CHI` and constructs augmented radial partners. If the augmented radial integral is at most `1e-10`, it uses `normFacOpsi=1` and continues the transform. Check normalization independently. These orbitals are not the separately solved C1 reference functions. |

Use the [native preflight](../reduction/common-space/native-symmetry-preflight.md)
and [provider profile](https://github.com/eragasa/projectkoios-simulations/blob/821b492ccd709f76a90eb8aae575eac7efd2f78d/docs/architecture/projectkoios/integrations/quantumespresso/saved_state/ultrasoft-reference-preflight.md)
as requirements, not a new decode. In a future authenticated read, check UPF
2.0.1, `q_with_l=T`, `nqf=0`, `nqlc=5`, six radial beta channels with
$l=(0,0,1,1,2,2)$, positive radii for the direct $1/r^2$ augmentation path,
and the grid length and integration weights for every radial array.
These angular labels imply 18 expanded columns per site, not six. Require
36 entries each for the radial `PP_DIJ` and `PP_Q` matrices and reconcile
all index conventions, including which triangle is consumed.

For one-based radial indices $i\le j$, enumerate
$L=|l_i-l_j|,|l_i-l_j|+2,\ldots,l_i+l_j$. The **expected** `PP_QIJL.i.j.L`
inventory is 34 keys across 21 unordered pairs: 9, 8, 10, 4 and 3 keys for
$L=0,1,2,3,4$ respectively. This counts required records, not nonzero radial
functions. Require every key exactly once, consistent with its angular attribute
and composite index $j(j-1)/2+i$. QE checks these associations in
`upflib/read_upf_new.f90:409–458,472–500`; the pinned JDFTx reader uses dotted
name fields and orders the pair. Reject missing, duplicate, mismatched or
nonfinite data before relying on parser success.

## Qualify physical actions, not just parsing

1. **Core and density.** JDFTx truncates and transforms the partial core
   (`electronic/SpeciesInfo_core.cpp:50–98`) and includes it for exchange and
   correlation (`electronic/ElecVars.cpp:263–272`). Check the transformed core
   and its contribution separately from the valence charge. Verify nonzero
   reciprocal components of the augmentation density and its contribution to
   the potential, including mixed channels (`electronic/SpeciesInfo_augment.cpp:110–175`,
   `electronic/ElecVars.cpp:393–395,645–688`). Agreement at zero transfer alone
   does not check those terms.
2. **Overlap.** JDFTx integrates radial data by a spherical Bessel transform
   (`core/RadialFunction.cpp:149–160`) and expands `Qint` over angular channels
   (`electronic/SpeciesInfo.cpp:206–250`). QE calls `compute_qqr` at zero and
   assigns site matrices (`upflib/init_us_1.f90:239–246`, `upflib/qvan2.f90:170–210`).
   Compare the actions built from each solver's own projectors and augmentation,
   not `PP_Q` against an expanded matrix. Check angular bases, projector order,
   site phases, radial endpoints, interpolation, positivity and normalization.
3. **Hamiltonian.** JDFTx `electronic/ElecVars.cpp:645–688` acts on the current
   columns `C[q]` and forms a subspace matrix. The gradient path subsequently
   subtracts an overlap term (`electronic/ElecVars.cpp:413–421`). Neither the
   projected matrix nor that gradient is a general trial response. Require a
   reviewed observation of the screened action on specified columns at fixed
   density, with fresh projector contractions, on **each** side. Separate a
   matched-input action test from the comparison of two independently converged
   self-consistent solutions. Without the former, a discrepancy in the latter
   cannot be attributed to a reader, quadrature rule or screening alone.

### Match the plane-wave normalization

JDFTx's overlap starts with the cell volume $\Omega$ times the coefficient
column, then adds augmentation (`core/GridInfo.cpp:52–55`,
`electronic/ColumnBundleOperators.cpp:339–343`, `electronic/SpeciesInfo_augment.cpp:29–37`).
For matching plane-wave supports at fixed cell and point, let $U$ be the
unitary map from common to JDFTx ordering, including verified origin phases. For
common basis functions $e^{i(k+G)\cdot r}/\sqrt\Omega$ propose the coefficient
map $T=U/\sqrt\Omega$ into the volume-weighted convention, using bohr for
lengths. Verify it against a plane wave and a phased pair before use. With
$O_J,H_J$ the native overlap and Hamiltonian forms, pull them back as
$T^\dagger O_J T$ and $T^\dagger H_J T$, converting energies once. For the
dual columns $O_J(TX)$ and $H_J(TX)$ apply $T^\dagger$, **not** $T^{-1}$. The unaugmented overlap must become $I$. A factor comparison also
needs an independently justified projector-coordinate map. If supports differ,
identify the common span and bound omitted terms; otherwise do not subtract.

Use complex probes including directions outside the occupied span. Compare
both the correction and full overlap, and require independently verified
energy zeros before comparing Hamiltonian actions. A constant shift is $cS$,
not $cI$ in general. In each solver separately form $G_F=F^\dagger SF$ and
$K=F^\dagger HF$ on the same eight signed C1 trials represented in its own
basis. Apply C2's symmetric orthogonalization and compare the directed blocks
in eV, including their imaginary parts, with no phase fit or refit. Intersite
blocks are invariant under the constant shift. C1 supplies common trial data;
this would not be independent validation of the radial solutions themselves.

## What ordinary outputs establish

`electronic/Dump.cpp:140–145,259–311,476–491` exposes wavefunction, eigenvalue,
projection and reciprocal-index output paths. In particular, `BandProjections`
contracts the solver's atomic partners against band columns and writes
$|p|^2$ to seven decimal places. See `electronic/IonInfo.cpp:495–503` and
`electronic/SpeciesInfo_atomic.cpp:155–176` for the partner selection. Neither
the phases nor arbitrary C1 trial actions are in that table. Even complex
projections onto a finite band set would require C2's omitted-energy check.
No qualified full-action export for this comparison was established here.

Two synthetic discriminators for a future provider test:

- In an orthonormal two-site basis the matrices with zero diagonal and real
  hoppings $+1$ and $-1$ eV have the same ordered eigenvalues and every site
  weight is $1/2$. The signed blocks differ by 2 eV in the fixed frame.
- For volume 4 in atomic units, $O_J=4I+2vv^\dagger$ with $v$ a unit vector
  and $U=I$, the common overlap is $I+vv^\dagger/2$. Using $T^{-1}$ for the
  response instead of $T^\dagger$ multiplies it by four.

## Proposed first comparison and stopping rules

Start with the same fixed periodic cubic box, explicit Γ point, two sites and
neutral eight-electron unpolarized state as C2. Require explicit PBE and match
physical occupations, not just numeric array entries: JDFTx `SpinNone` has
weight two and unit internal full occupations (`electronic/ElecInfo.cpp:47–112,204–216`).
Check for partially filled degenerate groups and competing solutions. Require
the core-overlap check (`electronic/IonInfo.cpp:76–81,115–151`); stop rather
than relaxing a guard.
Check actual symmetry, grids and bands. Pin units: JDFTx cutoff inputs are
Hartree (`commands/elec_misc.cpp:25–41`), not QE Ry. Select PBE independently
of the UPF log (`commands/elec_ex_corr.cpp:29–34`). Refine wavefunction and
density cutoffs, FFT grids, SCF and orbital tolerances separately in each
code. Bound radial quadrature and interpolation errors without altering the
UPF mesh.

Increase the periodic box size before making isolation claims. JDFTx
`Isolated` truncates on the three-dimensional Wigner–Seitz cell and specifies
a maximum charge separation of half the box length along each truncated axis
in the ordinary mode (`commands/coulomb_interaction.cpp:54–86`). Test density
tails and truncation separately. It is not QE's Martyna–Tuckerman correction;
compare limiting observables, not two differently corrected finite boxes as
though their potentials were identical.

Before seeing results, freeze the comparison scope, state and trial maps,
outputs and independent numerical budgets. For a block discrepancy $r$ in
Frobenius norm, total justified error bound $b$ and tolerance $t$ in eV, require
$r+b\le t$ for agreement; $r-b>t$ gives disagreement, otherwise inconclusive.
Missing identity, metric, state or frame correspondence makes the comparison
undefined. Matching spectra alone would remain a spectral check. Sharing the
ionic file cannot validate its physical accuracy or the bulk reduction.

Project Koios Simulations owns any future native reader, action observation
and execution integration. KSD owns the comparison and interpretation. Separate
review and authorization are required for native access, staging, software and
license choices, builds, commands, resources, retention and each run. No new
dependency, protected data access, calculator execution, [protocol](../research-protocol/README.md)
change, rank repair or evidence admission follows from this assessment.
