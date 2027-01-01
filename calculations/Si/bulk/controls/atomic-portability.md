# C1 V — are the scalar state and augmentation operands defined?

**Two source questions block portable qualification.** The scalar core has
no physical angular partner, but QE compares a field not assigned for that
core. The packed augmentation reader defines zero monopoles for unlike
angular momenta, but the atomic importer does not copy those zeros into the
array used for density. Neither finding is an observed silicon failure.
A numeric result, even a reproducible one, cannot establish that every
operand had a defined value.

This is the source-only follow-up to the [Simulations observation
requirements](atomic-observation-requirements.md), restricted to [occupied
V](atomic-reference.md): one process and test configuration, `iswitch=2`,
`rel=1`, unpolarized, `[Ne] 3s2 3p2` and `3s2 3p2`, self-consistent,
non-PAW ultrasoft, no GIPAW restoration. References below are to [QE 7.5
`atomic/src`](https://github.com/QEF/q-e/tree/770a0b2d12928a67048e2f3da8d10d057e52179e/atomic/src)
unless marked `upflib`. The candidate resolutions came from the Simulations
source assessment. This note evaluates the stock source and the requirements
on any correction. It does not evaluate a patch or a deployed executable.

## Scalar all-electron states

`ld1_readin.f90:322–335` calls `el_config` for this nonblank configuration.
The nonpointer `intent(out)` array `jj` has no incoming values on which to
rely. `el_config.f90:29–32,62–90,126–157` expands `[Ne]` into slots 1–3
without assigning their `jj`; the explicit states in slots 4–5 get scalar
zero. There is no `rel=2` adjustment here. The scalar `lschps` call does
not take `jj` (`scf.f90:65–70`). The issue is **use outside the solve**:

- `run_test.f90:240–272` scans all AE states for each test label and also
  compares the angular fields. Fortran does not promise short-circuit
  evaluation of `.and.`. Verify the association `nstoaets=(4,5)` using
  defined valence fields, state order, occupations and actual column lineage.
  `write_resultsps.f90:180–205` scans backwards and can reach these matches
  before the core; this does not validate the earlier scan.
- `write_results.f90:334–375` tests `jj` equality **before** the scalar
  overlap calculation. For one spin and the stated occupations there are
  six upper-triangle pairs among the three s states and three among the two
  p states. Seven of these nine intended pairs involve the core, including
  its three diagonals. Only the `3S` and `3P` self pairs use valence fields
  alone. Do not treat overlap-table membership or absence as a state or
  normalization oracle. Independently check the ordered radial columns.
- The problem extends beyond the core entries. The setup assignment of
  `core_state` in `ld1_setup.f90:103–121` is for mode 3. In mode 2 the
  whole-array copy before `set_conf` precedes the active assignments there.
  The first-configuration `save_ae` also copies entire arrays, including
  inactive tails of `nn,ll,jj,oc,isw` for which the configuration parser
  supplies no general definition. No later configuration restores these
  backups in V (`run_test.f90:73–84,153–155,188–209,240–257`). Unused
  destinations do not establish that the sources were defined.

**Candidate resolution for review.** Assign the same scalar zero sentinel
as for explicit states inside the core-fill loop for this profile, not by
prefilling the caller. This would define a comparison field, not measure a
core angular partner: keep that observation not applicable. Guard the
pre-`set_conf` copy by actual need for PAW-as-GIPAW restoration (off here;
`ld1_readin.f90:218–222`), and omit the single-configuration backup while
retaining `etot0=etot`. Alternatively, demonstrate that every reachable
consumer accesses only defined elements. Fixing just the label comparison
would leave the table and copies unresolved. Require checks of all nine pair
identities, the valence map, output order and unchanged energy bookkeeping.
No inference extends to multi-configuration, spin-orbit or GIPAW paths.

## Unlike-angular-momentum monopoles

Distinguish three arrays on the `q_with_l` path. The [expected profile](calculator-compatibility.md)
has six radial projector labels $(0,0,1,1,2,2)$. This is a conditional index
analysis, not a new read of a pseudopotential.

1. `ld1_readin.f90:608–621` and `import_upf.f90:31–46` lead to the
   [packed reader](https://github.com/QEF/q-e/blob/770a0b2d12928a67048e2f3da8d10d057e52179e/upflib/read_upf_new.f90#L462-L502).
   `upflib/read_upf_new.f90:105–111,462–502` zeroes `qfuncl` and reads
   $L=|l_i-l_j|, |l_i-l_j|+2,\ldots,l_i+l_j$. For unequal labels the packed
   $L=0$ entry therefore remains a **defined zero**.
2. `import_upf.f90:115–139` copies each packed radial monopole to `qvan`
   in both orders. But the separate `qvanl` loop starts at $|l_i-l_j|$,
   with unit stride. It never assigns the unlike-label monopoles. No
   initializer is present at `ld1inc.f90:111` and no other definition for
   those entries was established on this path. The `PSQ` branch selects
   `qvanl`, not `qvan`. Of 36 ordered pairs per row, 12 have equal labels
   and 24 do not. These are storage counts, not 12 nonzero contributions
   to each state.
3. `chargeps.f90:63–94` sets unmatched contractions to zero but the
   density expression references `qvanl` at $L=0$ for **all** ordered
   pairs. A zero multiplier is not a definition of the other operand.
   This concerns both `start_potps.f90:30–39` and `run_pseudo.f90:80–90`.
   In contrast `newd_at.f90:31–51` guards the corresponding integral by
   projector matching. The [matching-block density formula](atomic-density-bound.md)
   describes the intended mathematics, not a proof of safe native access.

**Candidate resolution for review.** For this non-PAW branch only, after
pair import and before first use, complete the active `qvanl` monopole plane
from the already expanded radial `qvan`. First establish that mesh lengths,
projector order, packed indices and the two orientations agree. Require
unchanged equal-label monopoles and higher multipoles, and defined zeros for
both orders of every unlike-label pair. Do not copy integrated `qq`, rely on
static storage appearing zero, or fill gaps in an observation after the fact.
An alternative that avoids the reads would need separate review of every
consumer and any change in numerical evaluation order.

## What remains unverified

The [synthetic controls](atomic-portability-controls.md) separate operand
coverage, event selection and precision. Even a successful source correction
would not export the seven raw returns or the earlier density. For example,
a verified converged AE path with five occupied binary statuses, a faithful
aggregate warning branch and complete warning-free output could imply five
zeros (`scf.f90:38–77,128–147`); that is conditional inference, not a raw
record. The final PS aggregate is not checked (`run_pseudo.f90:147–168`).

The [charge and grid assessment](atomic-charge-grid.md) examines two more
questions: the first read of the ionic valence and subtraction outside the
active radial grid.

Before a native proposal, require a separate review of source coverage and
alternatives, observation effects, test oracles, build identity and numerical
budgets. A changed source is a distinct candidate, not a validated equivalent
of stock QE. Simulations owns any provider work; KSD retains the scientific
checks. No patch, observation mechanism, execution or [readiness](atom-to-bulk-readiness.md)
change follows here.
