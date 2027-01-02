# C1 — which silicon atomic functions could define a site frame?

**Design and verification plan only.** Start with the occupied $3s$ and $3p$
channels of a neutral, spherical, spin-unpolarized Si reference. Ask separately
whether the same screened atomic operator has a second bound $s$ direction.
The first comparison can be useful even if the second is inconclusive. Neither
a UPF label nor a printed `4S` line identifies the $s^*$ of a crystal model.
No atomic calculation, executable qualification or evidence admission is reported.

## Fix the ionic model, not the answer

Use the historical [S1 parent inventory](../simulations/evidence/sssp-1.3.0-pbe-efficiency-qe-7.5-accepted-s1-parent-scf-gamma-k10-c42/external-artifact-inventory.json):
occurrence `si-accepted-s1-parent-scf-gamma-k10-c42-20261031T070321Z`,
`run/Si.pbe-n-rrkjus_psl.1.0.0.UPF`, 1,299,382 bytes, SHA-256
`ae3aefd0811f9499dbc4a72f1f9ae02ef4fc7f3568bf6f559b68668719c69e2b`.
The [B1 verifier](../common_space/diagnostics/pseudopotential_radial_channels.py)
binds the S1, C6 and C12 copies to that identity. Its `PP_PSWFC` inventory is
`3S` ($l=0$) and `3P` ($l=1$), not five spatial orbitals. The six radial beta
projectors are nonlocal operator data, not extra valence functions.

For a separately authorized preflight, resolve only the declared S1 path with
`SiliconNativeStorageMigration.retained().locate(recorded=...)` under the
[pinned migration](../protocol/path-migrations/native-storage-001/). Require a
regular, non-aliased source and verify size and digest before parsing. Bind an
isolated, read-only input copy to the same digest before and after the attempt;
verify the file actually opened. No search, conversion, edited grid or fallback.
Require Si, UPF 2.0.1, four valence electrons, scalar PBE ultrasoft without SOC
or PAW, nonlinear core correction and the angular-momentum-dependent augmentation
records. Check the imported radial grid, projector order and cutoffs, nonlocal
coefficients, integrated overlap charges, augmentation and core density against
the source. A successful XML read is not this check. The [S1 grid
assessment](atomic-grid-sensitivity.md) quantifies input-dependent integration,
projector and gradient sensitivities without verifying a native import.

The file fixes the ionic model, not screening, occupation, spin, energy zero
or the shape of a self-consistent orbital. Keep the UPF generating data, the
new pseudo-atom and the all-electron comparator distinct. The [selected
PseudoDojo baseline](../../../../specification/dft-pseudopotential-library/v1/index.md)
would require its own inventory and atomic study; C1 does not substitute S1 for it.

## Proposed state and input checks

Use QE `ld1.x` in **test** mode, not pseudopotential generation. The following
are proposed field values for review, not a runnable deck or an approved protocol.
The two rows are separate attempts with different prefixes and empty work areas.

| Question | `&input` all-electron `config` | `&test` valence `configts(1)` |
|---|---|---|
| V — occupied reference | `[Ne] 3s2 3p2` | `3s2 3p2` |
| S — optional empty-channel probe | `[Ne] 3s2 3p2 4s0` | `3s2 3p2 4s0` |

- `&input`: `zed=14`, `iswitch=2`, `rel=1`, `lsd=0`, `max_out_wfc=7`.
  Use self-consistency (`noscf=.false.`), no external confinement, no
  self-interaction correction (`isic=0`) and no Latter correction (`latt=0`).
  Changing the asymptotic potential to induce binding would change the test.
  Omit scattering diagnostics (`nld=0`, `deld=0`).
- `&test`: `nconf=1`, `lsdts(1)=0`, `frozen_core=.false.`, `file_pseudo`
  naming the exact staged UPF. Leave `file_pseudopw` blank. Disable the optional
  spherical-box test (`ecutmin=ecutmax=0`); its controls are discussed below.
  Mode 2 imports the functional from the UPF. Check the resolved functional,
  not just a requested `dft` string. Reject an inconsistent import.
- Require 14 electrons all-electron and four pseudo-valence electrons, net
  charge zero on both sides. The Ne core has ten electrons; `frozen_core`
  concerns the test's all-electron calculation, not removal of the UPF core
  correction. Check identical valence occupations after QE maps the labels.
  In the spherical unpolarized interpretation the $p$ shell has two electrons
  in total, equivalent to $2/3$ per spatial component including spin.

This is a **constrained open-shell average** chosen to supply scalar spatial
candidates. It does not identify a free-atom term, prove a singlet ground state
or describe a paramagnetic phase. A spin sensitivity study would separately
specify, for example, one $3s$ electron per spin and $3p$ counts $(2,0)$ on a
fixed axis. It would require its own spin-resolved state and output checks, not
averaging two radial solutions into V. It is not part of either row.

In S, `4s0` requests a zero-occupation solution, not an electron promotion.
Require V and S to agree on the occupied solution and screened operator within
predeclared numerical uncertainty, including local potential in a common zero,
nonlocal coefficients and occupied projectors. If the comparison is unavailable,
S cannot be attributed to V. An occupied promotion would change the density and
ask a different question. Neither an orbital spacing nor the difference between
absolute all-electron and pseudo total energies is a measured excitation energy.

## What QE 7.5 would have to demonstrate

Source inspection refers to [QE 7.5, `atomic/`](https://github.com/QEF/q-e/tree/770a0b2d12928a67048e2f3da8d10d057e52179e/atomic)
at `770a0b2d12928a67048e2f3da8d10d057e52179e`, not an installed binary. Paths
below are relative to `atomic/src/`; see also the [input reference](https://github.com/QEF/q-e/blob/770a0b2d12928a67048e2f3da8d10d057e52179e/atomic/Doc/INPUT_LD1.txt#L934-L1016).

| Check | Source and consequence |
|---|---|
| Mode and lineage | `ld1.f90:12–60`, `ld1_readin.f90:72–119,249–266,353–359,540–578,606–620`, `ld1_writeout.f90:39–45`: mode 2 reads the UPF rather than generating the mesh; a blank output pseudopotential name avoids export. |
| Actual operator | `import_upf.f90:42–163`, `chargeps.f90:63–93`, `newd_at.f90:33–49`: check the imported grid and functional, `qq`, monopole augmentation in the spherical charge and screened nonlocal coefficients. This is not the periodic plane-wave metric qualification. |
| Labels and occupation | `el_config.f90:60–92,195–208`, `run_test.f90:48–84,138–150,228–274`: the driver matches labels to the all-electron configuration and solves both problems. The pseudo radial index is reassigned within each $l$: `3S`, `3P`, `4S` give $(n_{\rm ps},l)=(1,0),(2,1),(2,0)$ in S. Do not match by integer $n$ alone. |
| Solver status | `scf.f90:43–77,143–147`, `run_pseudo.f90:79–86,144–168`, `ascheqps_drv.f90:58–97`: the scalar all-electron path can clear an error for an empty state. The pseudo iteration solves occupied states, then requests all states; its final `nerr` is not checked before continuing. Successful exit and printed levels are insufficient. |
| Output identity | `write_results.f90:389–421`, `write_resultsps.f90:44–92,180–205`, `write_files.f90:30–40`: decode by ordered roles and field widths, not a dictionary keyed by label. |

For a single configuration and prefix `P`, require stdout, stderr, `P.test`,
`P.wfc` and `Pps.wfc`. In the proposed scalar profiles the standalone
all-electron columns run in reverse input order. After radius, `Pps.wfc`
contains **first** the pseudo columns in test order and **then** corresponding
all-electron columns with a tail-based phase convention. Expect `3S 3P 3S 3P`
for V and `3S 3P 4S 3S 3P 4S` for S. Verify the phase match independently;
near-zero tail products can make it unresolved. Check every radial row against
the imported grid, including formatting uncertainty. Reject missing, extra,
truncated, nonfinite or overflowed fields and stale, reordered or mixed attempts.

The radial writer uses `f20.12`; the scalar `.test` eigenvalues use `f15.5` in
Ry. Under verified round-to-nearest formatting the half-unit uncertainties are
$5\times10^{-13}$ in each radial field's units and $5\times10^{-6}$ Ry per
level, before solver and grid errors. Retain native numbers, units and the
versioned Ry-to-eV conversion. Do not infer extra precision from a printed
difference. Freeze mixing, `tr2`, iteration limits, state residual and uncertainty
budgets before a run. `dmixp.f90:60–68` tests a mean squared mixing residual,
not an eigenvalue error in eV.

Require explicit all-electron and pseudo convergence and final per-state status
or independently qualified residual evidence. Stop on unresolved errors, node
warnings, zero-norm fallback, failed positivity, iteration exhaustion or an
unexplained state change. If ordinary outputs are insufficient, record **not
established**. A provider-side observation design would need separate review;
no new QE hook, parser, linked build or invocation is approved here.
The [V output audit and synthetic controls](atomic-output-audit.md) trace the
unchecked final pseudo solve, repeated radial roles and limits of the optional
potential diagnostics.

## Radial comparison and the bound-state test

Write a spatial function as $u_l(r)Y_{lm}(\hat r)/r$, with angular norm one,
$r$ in bohr and $u_l$ in bohr$^{-1/2}$. For the all-electron scalar comparison
use the radial $dr$ norm, not a second $r^2$ factor. For pseudo radial columns
in one angular channel define

$$
b_i(u)=\int_0^{r_{c,i}}\beta_i(r)^*u(r)\,dr,\qquad
\langle u,v\rangle_S=\int u^*v\,dr+\sum_{ij} b_i(u)^* q_{ij} b_j(v).
$$

Here $r_{c,i}$ denotes the imported projector integration endpoint `ikk(i)`
expressed as a radius. Use only matching angular channels and the imported
radial `qq` convention. Reproduce the actual discrete rule, including the
small-radius series, logarithmic Simpson weights and endpoints
(`normalize.f90:39–79`, `int_0_inf_dr.f90:29–53`). Check each norm, same-channel
cross terms and positive Gram margins before any normalization for comparison.
The stock near-zero norm warning can leave a column unnormalized. A plain
sample dot product, a second augmentation or treating the nonlinear core
charge as valence probability changes the test.

1. **V:** decode the `PP_PSWFC` candidates separately from the authenticated
   UPF. Do not assume that `ld1.x` initializes its test from those columns:
   `import_upf.f90:145–162` does not copy `upf%chi` into `phis`, and
   `start_potps.f90:73–116` constructs occupied guesses from all-electron
   functions. Compare the candidates with the new pseudo solutions only
   after matching radial conventions and metric. Report norms,
   phase-independent squared overlaps and tail differences. Compare all-electron
   and pseudo energies by matched label, and shapes outside a declared core
   radius with a fixed phase rule. Do not require pointwise core equality or
   use an all-electron vector directly in a pseudo-space projector.
2. **S:** require a regular origin, a resolved decaying tail and an isolated
   level below the continuum of the **same** screened operator. For a fixed
   interior radius outside the projectors, bound the exterior integral of
   $|u|^2$ and its change under boundary variation. Establish the continuum
   from the asymptotic potential independently; neither the last grid value
   nor the bulk EIG zero defines it. Require the upper energy bound to lie
   strictly below the lower continuum bound. Track the state by overlap and
   interior weight, not only order, sign of a rounded energy or node count.
   QE matches outward and inward solutions and can extrapolate a tail
   (`ascheqps.f90:104–108,169–221,267–305`, `integrate_inward.f90:41–80`).
   A decaying fitted endpoint is not independent evidence of binding. A
   nonlocal pseudopotential need not obey the local node-ordering rule.
3. **Boundary control:** mode 2 imports the UPF grid. Varying input `rmax`
   does **not** extend it. A separately designed `test_bessel.f90:38–76,99–129,209–216,320–387`
   study could vary Dirichlet box radius `rm` inside the grid and basis cutoff
   independently on the screened potential. Require full projector support,
   recorded effective integration endpoints, at least three basis functions
   per tested channel and multiple cutoffs at each radius. For $l=0$ the code
   uses $q_i=i\pi/r_m$. The ultrasoft generalized solve prints three energies
   per channel (`f10.4` Ry), not the box eigenvectors needed for tail tracking.
   It is a sensitivity screen, not a sequence of larger self-consistent atoms.
   Require separately qualified boundary and discretization checks with
   radial-state information for a binding claim. If the available domain or
   precision cannot resolve stability, leave binding inconclusive. A level
   drifting with the wall or a scattering solution cannot supply a bound $4s$.
4. **Trial identity:** only after the previous checks, embed a candidate and
   the actual `Si:l=0:r=2` trial in one declared positive metric. Remove the
   normalized valence $s$ direction from both and apply the [B3 residual
   overlap test](orbital-evidence.md#atomic-character). Require both residual
   norms to be resolved above uncertainty. Report agreement, mismatch or
   inconclusive against a prospectively justified threshold. Even agreement
   would concern the trial, not an optimized Wannier orbital.

## Verification before using material data

These are proposed controls, not retained silicon measurements. A provider
would own native input/output tests; KSD would own the comparison decisions.

| Control | Independent expectation |
|---|---|
| Source and state | Reject changed bytes under the same name, generation mode, nonblank export target, a missing all-electron partner, or `4s1` substituted for `4s0`. A changed occupation cannot be silently interpreted as S. |
| Output and status | Keep both copies of repeated labels in their designated columns. Reject missing rows, duplicated attempts, unresolved phase, and a plausible empty-state line accompanied by a failed solve even on exit zero. |
| Radial convention | For synthetic $u=2r e^{-r}$ in atomic units, $\int_0^\infty u^2dr=1$; inserting an extra $r^2$ gives 3. Check finite-grid error against the omitted tail rather than renormalizing it away. |
| Metric and trial | For synthetic $S=\left(\begin{smallmatrix}2&1&0\\1&2&0\\0&0&1\end{smallmatrix}\right)$, remove the span of $e_1$ from $e_2$ and $e_2+e_3$. The squared overlap is $3/5$, not the Euclidean $1/2$. It is invariant under a sign change. A pure $e_1$ candidate leaves an undefined overlap. |
| Continuum discrimination | A free $s$ wave in a spherical box has lowest energy $\pi^2/r_m^2$ Ry for radius in bohr; doubling the radius quarters it. Reject a binding inference from this level. An energy interval touching the continuum is unresolved. |

## Handoff to the dimer question

At most, V would supply **candidate** site shapes and a phase convention.
Specify real $p_x,p_y,p_z$ harmonics proportional to $x/r,y/r,z/r$ in one
right-handed frame; fix each radial sign by a resolved overlap with a frozen
reference before looking at a bond. Record the grid, units, interpolation,
normalization, atom placement and projection loss. Recompute the Gram matrix
in each recipient's own metric. Do not transport the atomic metric, screened
potential, occupation or absolute eigenvalues as crystal onsite terms.

The [no-refit dimer test](../protocol/decisions/atom-to-bulk-operator-reduction.md)
needs independent state and spin tracking, isolation, bond geometry, signed
site frames and orthogonalization checks. No hopping follows from an isolated
atomic level. Four spatial candidates per site do not complete a ten-orbital
basis or repair S110. C1 changes no [hopping-first gate](../research-protocol/controlled-reduction-protocol-hopping-first.tex),
sampling role or parent/confirmation boundary.

Before requesting execution, freeze the exact provider and build, input bytes,
output and failure contracts, numerical budgets, resource limits, isolated
scratch, retention and rights, and obtain explicit authority for each attempt.
An unresolved V blocks its transfer. An unresolved S leaves the extra direction
unidentified; it does not invalidate a separately qualified V.
