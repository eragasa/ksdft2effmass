# C1 V — valence charge and active radial grid

Two further questions from the [portability assessment](atomic-portability.md)
remain open for stock QE 7.5. The test path compares `zval` before establishing
its value. The pseudo potential update subtracts two arrays over their full
capacity although the preceding assignments cover only the active rows.
**The first can affect a branch; the second concerns in-bounds reads, not
demonstrated contamination of the active grid.** Neither is an observed
failure of silicon.

This source assessment follows the Simulations review for [occupied V](atomic-reference.md)
only: `iswitch=2`, one configuration and spin slot, scalar relativistic,
non-PAW ultrasoft UPF. References are to [QE 7.5](https://github.com/QEF/q-e/tree/770a0b2d12928a67048e2f3da8d10d057e52179e),
under `atomic/src` unless marked `upflib`. The [invented controls](atomic-charge-grid-controls.md)
check the reasoning. This note does not review any actual patch or executable.

## Three distinct valence-charge questions

1. **What does the configuration imply?** `ld1_readin.f90:562–590`
   computes `zdum` from the nuclear charge number $Z$, positive all-electron
   occupations $a_i$ and positive test occupations $p_j$ of configuration 1:

   $$
   z_{\rm occ}=Z-\sum_{a_i>0}a_i+\sum_{p_j>0}p_j
   =14-(2+2+6+2+2)+(2+2)=4.
   $$

   This is the positive ionic valence in elementary-charge units, not the
   net charge of the atom. Check both occupation lists and the state mapping
   separately; equal changes to the two sums cancel.
2. **Is the value read before import defined?** The module `SAVE` in
   `ld1inc.f90:12–15,96–100` retains state but does not initialize `zval`.
   It is absent from `&input` and `&test`; `&inputp` includes it. The zero
   default, input and broadcast for `&inputp` are in the mode-3 generation
   path (`ld1_readin.f90:72–125,362–393,487–498,717–734`). No prior
   definition was established for mode 2. At `ld1_readin.f90:592–604` the
   comparison to zero reads `zval` **before** the assignment from `zdum`.
   A defined nonzero value differing from `zdum` by more than `1.d-8` would
   take the mismatch branch. An undefined operand permits no such prediction.
   This comparison is not a check of UPF contents.
3. **What did the provider import?** Only afterward does the UPF path call
   `import_upf` (`ld1_readin.f90:608–619`). The v2 reader takes `z_valence`
   from the header (`upflib/read_upf_new.f90:68–74,209–236`).
   `import_upf.f90:41–49` assigns `upf%zp` to `zval`, overwriting rather
   than comparing it with the configuration result. `write_resultsps.f90:36–42`
   prints the later charge as `f6.2`. Neither that display nor successful
   import proves the earlier branch, exact value or identity of the file opened.

**Candidate resolution.** In mode 2 assign `zval` directly from the completed
`zdum` before any read of `zval`. Preserve mode 3's supplied-value and
noninteger checks; do not apply this reasoning to mode 4. A definition fixes
only the second question. Independently retain the occupation result, verify
the [S1 identity and actual opened input](atomic-reference.md), decode its
valence and correlate it with the value actually imported in the same attempt.
All three charge records must support four for V. Reject established
contradictions; incomplete association or precision cannot establish agreement.
Do not use the generation comparison threshold as a scientific tolerance or
silently replace the imported value with the expected one.

## Which potential rows are valid?

Write $N=$ `ndmx` for radial capacity and $m=$ `grid%mesh` for active length.
`upflib/radial_grids.f90:38–44,114–128` gives $N=3500$ in this source.
`ld1inc.f90:258–259` declares `vpstot(ndmx,2)` and `vpsloc(ndmx)`.
For the profile here `import_upf.f90:59–65,161` takes the mesh from the UPF
and assigns the local ionic potential $L$ on rows $1:m$. `start_potps.f90:33–39`
forms the total input $V=L+S$ there, with screening potential $S$; all three
potentials are in Ry. Neither assignment supplies rows $m+1:N$.

`run_pseudo.f90:80–91` removes $L$ from $V$ using `vpstot(:,is)` on both
sides and `vpsloc(:)` on the right. For $m<N$ this expression includes two
padding reads and one padding write per extra row per spin slot processed.
No definition of those tails was established before the first subtraction.
The active formula $S_i=V_i-L_i$ has no cross-row dependence. This does not
justify evaluating the other rows. When $m=N$ this particular gap disappears.

The surrounding operations are not symmetric:

- The optional `file_potscf` writes active rows only. For one spin `vpack`
  returns immediately; `dmixp` receives length $m$. On convergence or at
  the iteration limit it returns without replacing its input screening
  vector. Only strict convergence qualifies. The driver adds $L$ back on
  $1:m$ even on the terminal pass (`run_pseudo.f90:93–130,147–168`,
  `vpack.f90:13–15`, `dmixp.f90:60–80`). Floating subtraction followed by
  addition need not recover the original bits.
- The ultrasoft driver copies active potential rows into its work array
  (`ascheqps_drv.f90:78–84`). `newd_at.f90:31–51` instead uses projector
  endpoints `ikk` from `import_upf.f90:106–109`. Independently establish
  endpoint bounds within $1:m$ and valid quadrature. The subtraction fix
  would not verify these reads or the [monopole definitions](atomic-portability.md).

**Candidate resolution.** Limit the subtraction destination and both
operands to the same active section $1:m$. Preserve the active restoration,
branch order and spin selection. Require a record of which indices each
operation reads and writes, as well as comparisons of active values.
Initializing unused storage or observing unchanged active results alone
would not demonstrate that the operation respects this boundary.

## Scope of the conclusion

The [array coverage assessment](atomic-array-coverage.md) examines separate
AE copies, definition across iterations and argument extent in the PS energy call.

The valence-charge and radial-grid requirements do not qualify a changed
build, establish that the stock program produced wrong numbers, or supply the
[seven returns
and earlier density](atomic-observation-requirements.md). Simulations owns
provider implementation and observation mechanics. KSD owns the configuration,
identity and scientific checks. No native access, implementation, execution
or [readiness](atom-to-bulk-readiness.md) change is proposed here.
