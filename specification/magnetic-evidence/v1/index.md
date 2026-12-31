# Magnetic evidence for Kohn–Sham calculations — proposed v1

**Status: proposed scientific contract.** This is a design for interpreting
finite calculations. The first scope is collinear spin on a common signed axis,
without spin–orbit coupling (SOC), targeting Quantum ESPRESSO (QE) `nspin=2`.
Use `nspin=1` only as an unpolarized reference. The canonical materials are Fe
and Ni in both body-centred cubic (bcc) and face-centred cubic (fcc) structures.
We propose bcc Fe and fcc Ni first, with fcc Fe and bcc Ni as comparisons.
These are study targets, not predictions of magnetic order or phase stability.
No volume, numerical threshold, production input or wire format is fixed here.

This proposal does not amend the [physical](../../ksdft2Effmass.physical-specification.v1.md)
or [numerical](../../ksdft2Effmass.numerical-specification.v1.md) silicon branches.
Pristine pilot Si remains unpolarized; neutral P:Si remains collinear without
SOC; final B:Si requires a fully relativistic spinor
branch with SOC and a compatible host. An open shell alone does not establish
ferromagnetism.

## Three distinct statements

1. **Intent:** which magnetic configuration, if any, was requested? Record
   the spin representation, initial state, symmetry restrictions, applied
   fields and constraints separately. A seed is not a constraint. A restart
   must identify the predecessor and which initial values were actually used.
2. **Observation:** what did the identified calculation report? Preserve raw
   quantities, their units, extraction method and iteration. Record process
   completion, electronic convergence and, when relevant, ionic convergence
   separately. A missing moment is not zero.
3. **Interpretation:** which pattern is consistent with the final evidence
   under a named policy? Return the observed pattern independently of agreement
   with intent. Retain whether the solution was constrained or field-driven.
   No single self-consistent solution establishes a ground state, spontaneous
   order, a transition temperature or a thermodynamic phase.

## Identity and observables

Fix the parent model, cell and boundary conditions, ordered sites, chemical
identities, magnetic sublattices, and mapping to calculator types. Specify the
magnetic repeat cell or ordering wavevector and its reciprocal convention.
The cell and enforced symmetries must permit the proposed pattern. Distinct
magnetic types of the same element retain their chemical identity and exact
pseudopotential binding. Do not infer sublattices from atom order.

Record the common axis, channel ordering, occupation convention and relativistic
treatment. Never infer spin multiplicity from array shape. A magnitude loses
the sign needed to distinguish aligned and opposing moments. Noncollinear and
SOC branches require separate frame and component contracts; they are outside
this diagnostic and must not be reduced to a signed scalar by taking a norm.

For a collinear spin-only convention, let
$s(\mathbf r)=n_\uparrow(\mathbf r)-n_\downarrow(\mathbf r)$ be the signed
electron-number density difference along the declared axis. In cell $\Omega$, define

$$
 M_{\rm cell}=\mu_B\int_\Omega s(\mathbf r)\,d^3r,\qquad
 M_{\rm abs}=\mu_B\int_\Omega |s(\mathbf r)|\,d^3r.
$$

Here $\mu_B$ is the Bohr magneton; the sign follows the channel difference.
These are spin moments per cell, not magnetization per volume.
Require $|M_{\rm cell}|\le M_{\rm abs}$ within
the declared reporting and integration tolerance when both use the same field.
Neither $|M_{\rm cell}|$ nor a sum of absolute projected site moments defines
$M_{\rm abs}$.

A signed site moment $m_i$ in $\mu_B$ per site requires a named partition or
projection, its parameters, site identity and common axis. Record interstitial
or unassigned contributions when available. Never combine different projection
conventions into one order parameter.

For a complete partition of the same density, take nonnegative weights
$w_i(\mathbf r)$ summing to one pointwise, including the case of disjoint
regions covering the cell. For $m_i=\mu_B\int_\Omega w_i s\,d^3r$ require

$$
 \sum_i m_i=M_{\rm cell},\qquad
 |M_{\rm cell}|\le\sum_i |m_i|\le M_{\rm abs}.
$$

The first inequality follows from signed closure. For the second, integrate
$w_i|s|$ to bound each $|m_i|$ in units of $\mu_B$, then sum over the partition.
Apply the declared reporting and integration tolerances to both checks. Do not
impose these site checks on arbitrary orbital projections or incomplete regions.

## Bounded two-sublattice diagnostic

The first proposed interpretation covers two nonempty, equally populated
sublattices $A,B$ of equivalent magnetic sites. For each $X\in\{A,B\}$ with
$N_X$ sites, form its mean and the uniform and staggered components per site:

$$
 m_X=N_X^{-1}\sum_{i\in X}m_i,\qquad
 M=(m_A+m_B)/2,\qquad L=(m_A-m_B)/2.
$$

Exchanging sublattices changes the sign of $L$ alone; global spin reversal
changes both signs. Neither operation changes the magnitudes. These algebraic
identities do not imply energy degeneracy in an applied field. $M$ is a
per-site diagnostic, not the independently observed cell moment.

Before interpreting, require complete final evidence for the requested diagnostic,
including signed moments at all selected sites, a compatible cell moment, and
convergence and source correlation. Reject nonfinite values, invalid units,
nonphysical negative norms and nonfinite derived results. Do not replace them
with small moments. For each magnitude, a policy specifies
finite thresholds $0\le t_0<t_1$ in the corresponding units. Values at or below
$t_0$ are **small**, values at or above $t_1$ are **resolved**, and the interval
between is **indeterminate**. If an uncertainty interval crosses a boundary,
require the entire interval to support a classification or report indeterminate.
Thresholds, reporting precision and uncertainty treatment must be justified for
the intended use before examining outcomes. No universal defaults apply.

Check internal alignment with $d_X=\max_{i\in X}|m_i-m_X|$.
Both $d_X$ must be small for the FM and AFM rows below. Use separate cell
and site policies. Require same-sign sublattice means for FM and opposite
signs for compensated AFM. Check the cell moment independently in both cases.
If the evidence is inconsistent or more than one row would apply, withhold
the ordered label and report the conflict.

| Final evidence | Permitted interpretation for this cell |
|---|---|
| Resolved sublattice means and $M$, small $L$, resolved cell moment of the same sign as $M$ | Ferromagnetic (FM) pattern consistent with the observations |
| Resolved sublattice means and $L$, small $M$ and small cell moment | Compensated antiferromagnetic (AFM) pattern consistent with the observations |
| Both components resolved | Mixed uniform and staggered components. Inspect unequal opposing moments (a possible ferrimagnetic pattern); do not force an FM/AFM choice. |
| All selected local moments and cell moment small in a spin-enabled run | No resolved moment on those observables; report collapse relative to a resolved seed if applicable |
| Missing, incompatible, unconverged, ambiguous or internally cancelling data | Withhold the ordered label and give the reason |

Report collapse only relative to an actually applied, resolved seed in the
same site and axis convention. A small, indeterminate or unknown start cannot
support that comparison. An unpolarized calculation supplies a restricted
reference, not a measurement of collapse. An imposed total or penalty target
requires the observed residual and constraint status; reaching a target does not establish
stability after release. Unequal populations, other ordering vectors or more
sublattices require an explicit extension, not implicit reweighting.

## Paramagnetic interpretations

Paramagnetism (PM) is not a residual category in this table. For a proposed
zero-field disordered-local-moment approximation, declare the statistical model,
temperature or explicit disorder limit, configuration generator, cell sizes,
site correspondence, allowed signs on the common axis, constraints and sampling
weights. Collinear sign disorder does not sample arbitrary spin directions.
Distinguish input orientations from converged moments. For an observable $Q_c$
in member $c$, use finite nonnegative weights with $\sum_c w_c=1$ and
$\langle Q\rangle=\sum_c w_c Q_c$. Retain failed and collapsed members; do not
silently drop them or renormalize the remainder.

Report local second moments, uniform and staggered means and second moments,
and distance-resolved spin correlations or an equivalent ordering diagnostic.
Assess sampling uncertainty, size dependence, residual long-range order and
short-range correlations against the declared model. Zero means alone also
occur in mixtures of ordered domains. A finite ensemble can support a specified
PM approximation only within its tested scope. It cannot by itself demonstrate
a thermodynamic phase. An itinerant response model would require a separate
observable and acceptance contract. Smearing alone specifies neither model.

## Downstream use

Keep distinct spin spaces, magnetic cells and gauges separate. Before comparing
operators, identify the translation group, folding map, ordered spin basis,
metric, energy reference and alignment. Do not average eigenvalues as a proxy
for diagonalizing an averaged operator or infer a spin-resolved Hamiltonian
from a moment. This proposal leaves the closed [plane-wave record v1](../../ksdft-plane-wave-calculation-record/v1/README.md)
unchanged. See the [QE boundary](../../../docs/architecture/v2/ksdft2effmass/ksdft/magnetic-evidence.md)
and [synthetic verification plan](../../../docs/research/magnetic-evidence-verification.md).
