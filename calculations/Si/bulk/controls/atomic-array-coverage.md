# C1 V — array definitions across atomic iterations and calls

**An initialized array can become undefined again.** The potential copy at
entry to each all-electron (AE) pass, the kinetic-potential copy on a later
pass and the post-solve pseudo (PS) energy call have different requirements.
Checking just the active results, or stopping the audit at the final orbital
return, would miss them.

This follows three source questions from Simulations for [occupied V](atomic-reference.md).
All paths except `upflib/` are relative to [QE 7.5 `atomic/src`](https://github.com/QEF/q-e/tree/770a0b2d12928a67048e2f3da8d10d057e52179e/atomic/src).
Consider the proposed one-process, one-configuration, scalar-relativistic,
spin-unpolarized mode 2 with self-consistency, no self-interaction correction,
non-PAW ultrasoft PBE (gradient, not meta-GGA) and a nonlinear core correction
(NLCC). The findings are conditional on reaching these paths, not evidence
of an executed silicon failure or a change to active numbers. They are
additional to the [prior source concerns](atomic-charge-grid.md); no provider
patch, compiler or native execution was inspected here.

Let $N$ be `ndmx` (3500 here, `upflib/radial_grids.f90:38–44`), $m$ the
active mesh length and $s$ the spin count. `ld1.f90:33–51` calls setup and
then `run_test` in mode 2. `run_test.f90:76–83,138–142,228–239` sets the
configuration ($s=1$ here), calls `all_electron` and later `run_pseudo`.
Each requirement below concerns the Fortran source semantics, irrespective
of optimization, zero-filled storage or whether a diagnostic is printed.

## 1. Which entries of the AE potential may be copied?

`all_electron.f90:31–43` calls `starting_potential` before `scf`.
`starting_potential.f90:22–24,43–61` assigns rows $1{:}m$ of column 1 and
copies those rows to column 2 only for two spins. `vpot` and `vnew` both
have shape $(N,2)$ (`ld1inc.f90:249`, `scf.f90:19–46`). The unconditional
`vnew=vpot` references $2N$ elements. For V the initialization covers only
$m$ of these: the first column lacks $N-m$ definitions and the second lacks
$N$, even when $m=N$ for the latter. Module lifetime is not initialization.

The scalar call takes the chosen spin column. The one-spin mixer handles
$m$ entries and `vpack` returns immediately (`scf.f90:59–68,129–131`,
`vpack.f90:9–15`). Neither establishes full-array coverage before the first
copy. This is not an out-of-bounds claim. A possible resolution for review
is to copy only the active rows and spin columns on both sides and verify
all subsequent read sets. This is distinct from the PS ionic subtraction.

## 2. When does the AE kinetic-potential initialization expire?

`ld1_setup.f90:170–171` zeros the module arrays `vtau(N)` and `tau(N,2)`
(`ld1inc.f90:263–264`). `scf.f90:28–41` copies `vtaunew=vtau` at the start
of **every** iteration. Track the first iteration through its return:

1. On entry the setup zero covers this copy. The non-meta scalar call
   uses `lschps`, not the `vtaunew` argument of `lschps_meta`
   (`scf.f90:59–68`).
2. `scf.f90:99–107` calls `new_potential`, which passes the module `vtau`
   to `vxcgc` on the gradient path (`new_potential.f90:19–25,37–38,96–104`).
   Its nonpointer `intent(out)` dummy has extent $m$, not $N$
   (`vxcgc.f90:84–88`). **On entry**, the associated first $m$ elements
   become undefined. This is not an inference from an observed memory write.
3. The non-meta one-spin branch does not define `vtau`; the initial zeroing
   inside `vxcgc` and final rescaling are meta-only (`vxcgc.f90:144–195,244`).
   The later `vtau` mixing in `scf.f90:129–147` is also meta-only.
4. If another AE pass starts, its unconditional copy therefore references
   the undefined prefix. Convergence on pass one would avoid this later read,
   not the separate `vpot` problem.

Shortening the copy to $m$ **does not help**: the affected entries are the
active ones. A possible resolution for review is to omit the unnecessary
copy for non-meta functionals. A different remedy would require an explicit
output contract on every returning path. Check meta callers separately;
a global deletion or unconditional reset is not justified by V.

## 3. Does the PS energy call supply enough storage?

`run_pseudo.f90:147–168` calls `elsdps` after the separate final solver
call on the non-PAW path. `elsdps.f90:19–26,46–47,59–90` has **local**
`tau(N)` and `vtau(N)` arrays, not the module pair. For NLCC and a gradient
functional it passes both to `vxcgc` with `ndm=N` in the core-energy path.
The comment that this contribution is printed but not added to the total
does not remove the call.

| Actual in `elsdps` | Explicit-shape dummy (`vxcgc.f90:84–88`) | Element-sequence check |
|---|---|---|
| `tau(N)` | `tau(ndm,2)`, input | $N$ supplied, $2N$ required: short by $N$. |
| `vtau(N)` | `vtau(mesh)`, output | $N$ supplied, $m$ required: sufficient extent for $m\le N$. |

The issue is insufficient element count, **not rank difference alone**.
For sequence association with these explicit-shape arrays the dummy cannot
require more elements than the actual sequence supplies. One active spin
and no use of `tau` in the non-meta branch do not relax this requirement.
Conversely, this mismatch does not demonstrate an actual read past the end.
A candidate resolution would provide the full compatible input shape and
defined values for this non-meta call, or avoid this argument through a
separately reviewed interface. Neither establishes a meta-GGA kinetic density.

## Synthetic regression controls

The controls use sets of defined positions, not uninitialized machine data.
A missing definition invalidates a read even if a separate illustrative
numeric buffer contains zeros. Count labeled policies even if their extents
coincide. These tests of the reasoning do not exercise Fortran.

- **Copy coverage (24).** Use $N=8$, $m=5,7,8$, $s=1,2$. Mark only
  $1{:}m$ by $1{:}s$ defined. Cross row widths $m,N$ with column counts
  $s,2$. For width $w$ and count $c$ the excess is $wc-ms$: 12 cases have
  none and 12 read too much. For one spin the full copy misses 11, 9 and 8
  definitions respectively. Fill active positions $(i,j)$ with $i+10j$ and
  all others with zero in the numeric control. All 24 sums equal their
  active sums, including all 12 excessive reads.
- **Definition lifetime (108).** For each $m$ use one, two or three passes.
  Start with $N$ definitions. After each copy either skip the output call,
  invalidate the prefix and define none, invalidate and restore all but its
  last row, or invalidate and restore all $m$. Cross these four histories
  with copies of all $N$, just $m$, or just $m$ **only** for the last
  history (a synthetic consumer needing the output). The two incomplete
  histories with either unconditional copy and two or three passes give
  $3\times2\times2\times2=24$ traces with a bad read, first at pass two.
  The other 84 have none. Require the conditional consumer to retain every
  needed copy; dropping all copies is not a valid control.
- **Call capacity (144).** For each $m$ cross the two Boolean NLCC and
  gradient flags, input lengths $N,2N-1,2N,2N+1$ and output lengths
  $m-1,m,N$. Only 36 reach the call. Of those, 12 suffice, 12 lack input
  capacity only, six lack output capacity only and six lack both. Keep the
  108 bypasses separate from the sufficient calls. No element need be read
  to test declared capacity.

These checks do not recover [missing observations](atomic-observation-requirements.md)
or establish a portable executable. Keep [qualification](atomic-qualification.md)
blocked. No correction, build or execution is authorized by this assessment.
