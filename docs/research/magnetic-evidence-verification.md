# Magnetic order: assumptions and offline verification plan

**Proposed work.** These are synthetic inputs and analytical expectations for
future tests of the [magnetic evidence contract](../../specification/magnetic-evidence/v1/index.md).
They are not QE results, validation data, selected tolerances for a material or
a request to execute a calculator. The [architecture](../architecture/v2/ksdft2effmass/ksdft/magnetic-evidence.md)
separates provider translation from KSD interpretation.

## Canonical collinear comparisons

The proposed first benchmarks are bcc Fe and fcc Ni. Include fcc Fe and bcc Ni
as comparison structures. For each element and structure, compare competing
signed patterns along a common axis (`nspin=2`, no SOC). Keep `nspin=1` as a
separate unpolarized reference. No benchmark carries an expected winning state.

For an illustrative geometry check, use conventional cubic fractional coordinates
with edge $a>0$ and the following site maps, independently for each element:

| Structure | A sites | B sites | Volume per atom |
|---|---|---|---|
| bcc | $(0,0,0)$ | $(1/2,1/2,1/2)$ | $a^3/2$ |
| fcc | $(0,0,0),(1/2,1/2,0)$ | $(1/2,0,1/2),(0,1/2,1/2)$ | $a^3/4$ |

The fcc map alternates (001) layers. It tests one commensurate pattern, not
all AFM orders. Translation by a conventional cell edge preserves the signs;
the bcc centring translation and the fcc translation $(1/2,0,1/2)$ exchange
A and B modulo the cell in their respective examples. A one-site chemical
primitive cell cannot represent either alternating signed density by ordinary
periodic repetition. A constant sign on the same sites supplies the FM control.

A future campaign must specify the actual structural and magnetic cells,
volume per atom, type map, seed magnitudes, symmetry, constraints, occupations,
energy convention and competing patterns. At fixed volume per atom, the same
cubic edge cannot be used for both structures. Compare energies per atom for
the same element under matched conditions. Record the converged endpoint of
each trial, including collapse and changes of order. No Fe or Ni pseudopotential,
volume, trial amplitude or run protocol is approved by these examples.

## Which question can the evidence answer?

An ordered starting configuration tests whether a self-consistent solution
retains a proposed pattern. Competing seeds can converge to the same pattern,
exchange patterns, or lose all resolved moments. Compare final observations
before comparing energies. A constrained solution answers a different question
from an unconstrained one. A claim of stability would require competing states,
compatible energy definitions, numerical convergence and a declared scope.

For a collinear local-moment paramagnetic approximation we propose to study
sign disorder, not force every moment to zero. The comparison of these descriptions
by [Zhao et al. for MnBi₂Te₄](https://doi.org/10.1016/j.commt.2024.100007)
([author manuscript](https://arxiv.org/abs/2101.02539)) is a material-specific
motivation, not a prescription for Fe or Ni. The finite examples below show why
means alone cannot distinguish domain mixing from disorder. They do not select
a temperature, exchange model, special quasirandom structure or sampling law
for a real material.

## Independent numerical oracles

Unless varied explicitly, use one equivalent site on each of two sublattices,
a common signed axis, a complete two-region partition and an unconstrained,
converged synthetic endpoint. Moments are in Bohr magnetons per site; the cell
column is per two-site cell. For this partition only, the cell moment is the
sum. Use the listed constants directly, not expected values obtained by calling
the analysis being tested.

| Site moments $(m_A,m_B)$ | Cell | Uniform $M$ | Staggered $L$ | Expected interpretation |
|---|---:|---:|---:|---|
| $(2,2)$ | 4 | 2 | 0 | FM pattern |
| $(2,-2)$ | 0 | 0 | 2 | Compensated AFM pattern |
| $(-2,2)$ | 0 | 0 | −2 | Same AFM pattern, opposite staggered sign |
| $(-2,-2)$ | −4 | −2 | 0 | Reversed FM pattern |
| $(2,-1)$ | 1 | 1/2 | 3/2 | Unequal opposing moments; both components resolved |
| $(0,0)$ after the resolved seed $(2,-2)$ | 0 | 0 | 0 | Collapse in a spin-enabled calculation, not PM |

Additional numerical cases:

- **Spatial cancellation.** On two equal one-bohr³ regions, use signed density
  differences $+2,-2$ electrons per bohr³. Expect cell moment 0 and absolute
  moment 4 in Bohr magnetons. With zero density both are zero. Use a separate
  projected-site fixture with $(1,1)$ per site and cell moment 3 to check that
  an unassigned contribution is permitted. The same numbers must fail closure
  if the sites claim an exact partition of the whole field.
- **Absolute-moment bound.** Keep the exact partition with site moments
  $(2,-2)$ and cell moment 0. An absolute moment of 1 passes the cell-only
  inequality but violates the partition bound $4\le M_{\rm abs}$ in Bohr
  magnetons. Reject it. The value 4 saturates the bound; values above 4 can
  arise from sign changes within regions.
- **Incomplete projections.** Projected moments $(2,-2)$ give $M=0,L=2$.
  A cell moment of 1 precludes a compensated AFM label despite cancellation
  on the sites. For projected $(2,2)$ with cell moment $-1$, withhold FM
  because the cell sign disagrees. Do not apply exact partition closure here.
- **Seed resolution.** Hold the final pair and cell moment at zero. Replace
  the applied seed by $(1/16,-1/16)$ or $(3/16,-3/16)$. The magnitudes are
  small and indeterminate respectively under the thresholds below. Neither
  permits a collapse claim. A resolved seed requested but superseded by a
  restart with unknown moments also fails this comparison.
- **Internal cancellation.** Assign two moments $(2,-2)$ within each of A and
  B. Both sublattice means vanish while each maximum deviation is 2. Withhold
  the two-sublattice order label; do not report local collapse.

### Three ensembles with identical first moments

Let each site be $+1$ or $-1$ along the same axis. The signs below denote
configurations, not chemical types. Each listed member has equal weight.
The pair correlation $C=\langle m_A m_B\rangle$ and the two second moments
are in squared Bohr magnetons for this per-site normalization.

| Ensemble | Members | $\langle M\rangle,\langle L\rangle$ | $\langle M^2\rangle$ | $\langle L^2\rangle$ | $C$ |
|---|---|---|---:|---:|---:|
| Reversed FM domains | `++`, `--` | 0, 0 | 1 | 0 | 1 |
| Reversed AFM domains | `+-`, `-+` | 0, 0 | 0 | 1 | −1 |
| Independent signs | `++`, `+-`, `-+`, `--` | 0, 0 | 1/2 | 1/2 | 0 |

Each site has second moment 1 in every ensemble. Expanding the squares gives
$M^2-L^2=m_A m_B$ in every member, an independent consistency check. Include
a nonuniform control: weights $3/4,1/4$ on `++`, `--` give mean $M=1/2$ and
second moment 1. None of these two-site examples qualifies a PM material.

## Software and provenance cases

| Perturbation | Required outcome |
|---|---|
| Request AFM but supply the FM endpoint; then reverse intent alone | Report FM in both, with different intent agreement. Do not promote a constrained match to spontaneous order. |
| Supply only zero net, only absolute values, `nspin=1`, or a printed initialization | No signed ordered-state inference and no PM inference. Preserve unavailable versus measured zero. |
| Give an unconverged terminal step after a converged earlier step or a normal process exit without convergence | Withhold final interpretation. Never combine observations across iterations or attempts. |
| Change the source hash, predecessor, cell, site ordering without a map, units, projection convention or spin frame | Reject incompatible correlation. A consistent permutation of sites and map must preserve diagnostics. |
| Duplicate or omit a site; use unequal populations or a cell incompatible with the ordering vector | Reject malformed inventory or report unsupported pattern, as applicable. |
| Combine fixed total and species starts, encode a fractional start that rounds to 1, or demand distinct same-element starts on the current preparer | Withhold QE admission. Distinguish incompatible settings from unsupported provider translation. |
| Supply a noncollinear or SOC request to the collinear diagnostic | Report unsupported representation. Never convert a vector magnitude into a signed moment. |
| Set the absolute moment below the magnitude of the net moment for the same density by more than the declared tolerance | Report inconsistent cell evidence. Do not infer order. |
| Use a negative, nonfinite or unnormalized weight, repeat a member identity or lose a required member | Reject malformed weights or identity; retain an incomplete ensemble without an accepted aggregate. |
| Supply Boolean, numeric string, NaN, infinity, or a finite input whose aggregate overflows | Reject invalid numeric data or fail the derived observation explicitly. Never clip to an order threshold. |

Use synthetic small/resolved thresholds $1/8$ and $1/4$ in each observable's
own units for the scalar decision tests. Check both endpoints, adjacent
representable values on both sides, the open gap and an uncertainty interval
straddling a boundary. Compare the decision exactly, without a floating-point
allowance in the classifier. Use exact equality for the small dyadic oracles
above; any later nonexact quadrature needs an independently justified numerical
tolerance distinct from the physical decision thresholds.

### Deferred provider regression: odd electron count

Outside the Fe/Ni scope, plan a synthetic SOC request with bound pseudopotentials,
a valid axis, five valence electrons in the cell and zero spin-channel difference.
At the [audited pin](../architecture/v2/ksdft2effmass/ksdft/magnetic-evidence.md),
expect a parity rejection during structure resolution, before QE translation.
Six electrons with the same difference pass that parity check, not necessarily
translation. This distinguishes a provider restriction from a physical rule.
Do not alter the charge or impose a spurious collinear population to bypass it.

## Delivery and limits

Follow [the owner's test conventions](../../python/tests/README.md). Separate
`software_verification` of admission, correlation and interpretation from
`numerical_verification` of moments and ensemble arithmetic. Use `unit` for
isolated KSD logic and `integration` at actual provider or artifact boundaries.
Keep provider rendering and native parser tests with Simulations; exercise
KSD's adapters against the pinned public boundary without invoking QE. Preserve
existing neutral-spectrum, v1 serialization and frozen silicon regression tests.
No test in this plan claims scientific validation or convergence of a material.
