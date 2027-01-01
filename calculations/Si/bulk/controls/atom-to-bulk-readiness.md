# Silicon atom-to-bulk verification and execution readiness

**No C1–C4 calculation is ready to request.** The first question is whether a
provider can verify the final occupied atomic states it returns. Even a
complete set of radial files and a successful process exit leave that question
open. Resolve it before planning a dimer run. The [C1 V qualification
checklist](atomic-qualification.md) separates source findings from the
remaining observation, numerical and execution requirements.

This assessment covers the [exploratory S1 comparison](../protocol/decisions/atom-to-bulk-operator-reduction.md),
not a new bulk parent, a replacement for the [bulk readiness record](../simulations/readiness.md)
or an execution preflight. It uses retained identity records and source code,
not a fresh read of the pseudopotential or an executable inspection.

## Which results depend on which checks?

| Question | What can be checked now | Evidence still needed to use a result |
|---|---|---|
| [C1 V: occupied reference](atomic-reference.md) | The [B1 verifier](../common_space/diagnostics/pseudopotential_radial_channels.py) checks the S1/C6/C12 byte identity and literal `3S`, `3P` labels. These give four spatial candidates per site. | Verify the actual import, both self-consistent solutions, final state status, radial metric, precision and signs. Only the qualified pseudo functions could supply the proposed trial shapes. |
| [C1 S: optional empty channel](atomic-reference.md#radial-comparison-and-the-bound-state-test) | `4s0` leaves the electron count unchanged. A finite box can produce discrete levels even for a free particle. | Establish the same screened operator as V, a resolved level below the continuum and stability of the state under boundary and discretization changes. An unresolved S does not block a qualified V. Even a bound state would still need the [B3 trial comparison](orbital-evidence.md#atomic-character). |
| [C2: signed Si₂ block](dimer-hopping.md) | A sorted two-level splitting loses the hopping sign. In C2's synthetic example, band truncation reverses the sign despite a positive projected Gram matrix. | Require V, a tracked molecular state and independently qualified full overlap and screened Hamiltonian actions on all eight trials. Bound representation, isolation and numerical errors and test the two-center remainder before transfer. |
| [C3: transfer without refitting](coordination-transfer.md) | The cuts have known site and edge counts. Even at fixed operator, changing the orthogonalization can change the hopping. | Freeze eligible C2 strengths and uncertainties at the target distance before inspecting recipients. Establish each recipient's state, frame and actions. Report pair and all-site results separately; a pair pass does not establish lattice transfer. |
| [C4: independent solver](calculator-compatibility.md) | JDFTx 1.7.0 has a lowercase `.upf` reader path. `BandProjections` loses phase. | Verify the exact payload and imported operator before relying on the reader. A signed comparison needs V and matched C2 trials, states and qualified actions in both solvers. It does not require a cluster result. |

The optional S study and the independent solver address different uncertainties.
Neither can replace the occupied reference or qualify a missing QE action.
Format checks for C4 can be designed independently of V. A second solver using
the same ionic file would not validate that file's physical accuracy.

## First unresolved check: can we verify V from the outputs?

Consider C1's neutral spherical, scalar, unpolarized `ld1.x` test mode only:
14 all-electron and four pseudo-valence electrons, with occupied valence
$3s^2 3p^2$. The following distinctions follow from [QE 7.5 `atomic/src`](https://github.com/QEF/q-e/tree/770a0b2d12928a67048e2f3da8d10d057e52179e/atomic/src),
not from an observed failure of this atom.

| Source | Why the distinction matters | Required observation or stop |
|---|---|---|
| `dmixp.f90:60–80`, `scf.f90:130–147`, `run_pseudo.f90:147–164` | The mixer returns on convergence **or** the last iteration. Only a mean squared residual strictly below `tr2` sets `conv`. Nonconvergence can be followed by output. | Bind the iteration, limit, residual, threshold, convergence flag and warnings separately for the all-electron and pseudo loops. Reject exhaustion without convergence. A mixing residual is not an eigenstate residual. |
| `run_pseudo.f90:81,147–168`, `ascheqps_drv.f90:59–97` | The error check at convergence concerns the preceding occupied-state call. The final all-state call resets the aggregate, accumulates individual `nstop` values and returns a new `nerr` that the caller does not test before continuing. **V also takes this path.** | Require final per-state status tied to the emitted columns or independently qualified residual evidence for those states and the actual operator. A clean earlier iteration cannot substitute. For S also preserve the all-electron status before the empty-state reset in `scf.f90:60–77`. |
| `normalize.f90:39–79` | For an ultrasoft state the norm includes augmentation. When the absolute squared norm is below `1e-10`, the routine warns and replaces the divisor by one. | Reject the fallback. Independently check the radial norms with the imported integration endpoints, quadrature and `qq` before using the functions. Do not normalize away a discrepancy. |

The [residual feasibility assessment](atomic-residual-feasibility.md) distinguishes
an independent check of the emitted states from recovery of the solver status.
Neither the radial equations nor consistency with the screening have qualified
error bounds yet. The [rounded-record experiments](atomic-rounded-records.md)
distinguish precision limits from missing information. The [proposal for
Simulations](atomic-observation-requirements.md) asks how to establish final
state codes and the earlier augmented density. A residual cannot recover an
unrecorded solver status or override a known error.

A proposed verification fixture should distinguish the following cases. These
are expected decisions on invented records, not results of an implemented reader.

- Hold a plausible `P.test`, radial data and exit zero fixed. Change only the
  last pseudo `3P` status from success to error: reject the state. Remove that
  status without independent residual evidence: leave V unverified. Neither
  case supplies a dimer trial.
- Keep all labels but exchange the two `3P` roles in `Pps.wfc`. Check against
  independently distinguishable pseudo and all-electron columns, the latter
  matched to `P.wfc` with C1's phase rule. A list of labels cannot detect the
  swap. Reject mixed attempts and unresolved signs.
- At the iteration limit test residuals below, equal to and above `tr2`.
  Only the first satisfies the mixer criterion; it must still pass the other
  state checks. A zero-norm warning vetoes use even if the mixer converged.

## What must cross the boundary between systems?

**V to C2.** Record radial units and grid, the signed pseudo columns, phase
references, interpolation, tail and projection errors, and the right-handed
Cartesian axes. A phase reference whose overlap interval includes zero cannot
fix a sign. Recompute the trial Gram matrix in the recipient metric. Do not
transfer atomic screening, absolute energies or the radial metric.

For example, at one fixed recipient density and in one finite plane-wave basis,
let $F$ be the target trial matrix and $\widehat F$ its representation with
$\|F-\widehat F\|_2\le \epsilon_F$ in spectral norm. For the overlap $A=S$ or
the Hamiltonian $A=H$ in that basis, the two cross terms and the quadratic
term give

$$
\|F^\dagger A F-\widehat F^\dagger A\widehat F\|_2
\le \|A\|_2(2\|\widehat F\|_2\epsilon_F+\epsilon_F^2).
$$

With dimensionless normalized-basis coefficients this contributes to C2's
$\epsilon_G$ (dimensionless) or $\epsilon_K$ (eV for $H$ in eV) in a fixed
energy reference. It requires justified bounds on $\epsilon_F$ and the operator norm;
rounding a radial sample to 12 places supplies neither. Count this contribution
once. It does not bound omitted plane waves, a change of state or a change of
operator. Stop if the Gram positivity margin is unresolved.

**C2 to C3.** Preserve the signed directed block, strengths, remainder,
geometry, spin, branch, errors and failed controls. Predict with the two
strengths only. For a bare $N$-site cut the pair uses eight columns; the
all-site check needs $4N$ columns at the same density. C3's 56-site cut thus
requires 224 trial columns, not eight or just the occupied bands. For a
periodic recipient check positivity at every point and refine the density and
coefficient meshes separately. Neither the 64 labeled subsets nor these column
counts are an invocation budget. No passivation model has been selected.

**C2 against C4.** Compare matched-input actions separately from independent
self-consistent solutions. Check the nonlinear core, finite-transfer
augmentation and zero-transfer overlap separately. Verify the common support,
origin phases, volume factor and dual response map, occupations and Hartree/Ry
conversion. A successful read or matching levels cannot replace a signed
response. Keep periodic finite cells distinct from the two solvers' different
isolation corrections.

For a C3 or C4 comparison, missing state or frame correspondence makes the
subtraction undefined. With correspondence but no justified error bound, the
decision is inconclusive. Let $r$ be the observed Frobenius norm of the block
residual and $b$ the total error bound in that same norm, both in eV. For a
predeclared tolerance $t$ in eV, pass only if $r+b\le t$; fail if
$r-b>t$; otherwise report inconclusive. Do not drop missing members to pass a
set. No numerical tolerance is adopted here.

## Before any execution request

The [dependency declaration](../../../../python/pyproject.toml) and
[lock](../../../../python/uv.lock) at KSD `89faf9a8` pin
[Simulations `841f5e34`](https://github.com/eragasa/projectkoios-simulations/tree/841f5e34afd0a83c9a63da10c41a9d513c1caa80/src/python/projectkoios/integrations).
That revision includes QE `pw` SCF preparation, saved-state manifest checks
and plane-wave metric classification. None establishes arbitrary trial actions.
No `ld1.x` or JDFTx integration was identified in that source inventory. This
is not a claim about later provider revisions. The bulk executable inventory
lists `pw.x`, not a qualified `ld1.x`. The [native C6 preflight](../reduction/common-space/native-symmetry-preflight.md)
concerns another state and purpose.

Apply the [ownership boundary](../simulations/README.md#ownership) and
[preflight requirements](../simulations/execution-contract.md#calculation-preflight-record)
without borrowing bulk settings, occurrence IDs or prior authorizations:

1. **KSD scientific owner:** freeze the question, permitted use, exact state,
   inputs, comparison rules, independent verifier, warning policy and budgets.
   For V this includes mixing and iteration controls, state residuals, radial
   discretization, tail, norm and phase margins. Do not bundle S or Si₂ with V.
2. **Simulations provider:** identify tested preparation, staging, actual file
   opens, native observations and failure reporting. Verify the C1 output roles
   and negative controls. Any observation change, build or dependency update
   needs separate review and authorization. Do not implement a native reader
   or solver in KSD.
3. **Source and deployment:** obtain separate access and staging authority.
   Use only the [migrated](../protocol/path-migrations/native-storage-001/)
   S1 source specified by C1. Authenticate size and digest before decoding the
   same bytes; bind the isolated copy and actual opened input before and after
   use. B1's three-copy check is not an S1-only access path. For C4 also bind
   the lowercase name without changing the historical file. Resolve licenses,
   executable and library identities, clean revisions and exact input bytes.
4. **Operations:** enumerate each occurrence, command, maximum calls, retry
   policy, isolated new external roots, failure retention and stop conditions.
   Supply justified wall-time, thread, memory, scratch and retained-byte limits;
   these remain unknown. Bind compact records to external payload identities.
   Obtain explicit bounded authorization. No successful step starts another.

## Effect on the bulk reduction

The [hopping-first protocol](../research-protocol/controlled-reduction-protocol-hopping-first.tex)
remains controlling. Four functions per site cannot repair the ten-trial S110
rank failure. [Insufficient retained symmetry data](orbital-evidence.md) still
blocks CSD3 and dependent work; HF0–HF4 remain mandatory. Preserve S105 full
support and the [C6 108/108 and C12 864/864 roles](c6-c12-provenance/README.md#fixed-models-not-a-new-fit).
The revealed 408-point values remain evaluation-only; keep the unopened
402-point geometry and values out of design. This assessment authorizes no
access, execution, fit or evidence admission.
