# `rankN_wannier_validation` — prospective calculation protocol

**Status:** The [version 1 exact-root fixture](fixtures/rank-three-exact-root-v1/README.md) has a Lean replay of authored synthetic words. A separate [two-case pointwise execution](../executions/pointwise-rank-three-20261223t155837z/README.md) retains a checked numerical return and an observed rank-loss decision. The [frozen-window execution](../executions/frozen-window-20261223t190322z/README.md) retains two independently verified synthetic returns. This protocol does not grant execution authority; mesh integration, coupled updates, and localization remain prospective.

## Question and ownership

Can an independent `projectkoios-operator-reduction` implementation reproduce the declared mathematical operations of a finite-rank Wannier construction? Start by testing one exact pointwise initialization, then add one constrained selection step, and only later compare a complete representation with Wannier90. KSD owns the experiment, scientific comparisons, evidence policy, and [manuscript](../../../../docs/publications/papers/rankN_wannier_validation/manuscript.md). The new library is the intended implementation owner; Formal owns exact proofs and checked runtime bridges. Quantum ESPRESSO supplies future parent inputs and a pinned Wannier90 run supplies a future reference, not a source of expected values for the synthetic control.

## Stage 1 — projected-trial initialization

The [source-to-code trace for the trial overlap](projected-trial-overlap.md) defines the physical meaning of $A$, derives its finite representation, and maps the method premises to the planned checks. The fixture below starts with synthetic coordinates, not Bloch states from a parent calculation.

Use one sample in a four-state complex parent coordinate space with orthonormal basis $(e_1,e_2,e_3,e_4)$. All fixture amplitudes are dimensionless; there is no geometry, energy reference, or eigensolver input in this stage. Let $B\in\mathbb C^{4\times3}$ be the supplied orthonormal outer-window frame and $T\in\mathbb C^{4\times3}$ the trial columns. Keep their column order fixed. Form

$$
A=B^\dagger T,\qquad Y=BA,\qquad S=A^\dagger A=Y^\dagger Y,\qquad F_0=Y S^{-1/2}.
$$

Here $A$ contains outer-window amplitudes, $Y$ is the projected trial family in ambient coordinates, and $S^{-1/2}$ is the inverse of the positive Hermitian square root. Use it only when $S$ is positive definite. This is the exact operation in Souza, Marzari, and Vanderbilt, §III.D, eqs. (22)–(23), and an application of Löwdin symmetric orthonormalization.[^souza2001][^lowdin1950] It preserves the projected trial span and makes the output columns orthonormal; it does not select a subspace by optimizing over windows or localize a frame.

**Checked in Lean.** With exactly orthonormal $B$ and positive-definite $S=A^\dagger A$, the pinned [`Initialization.lean`](https://github.com/eragasa/projectkoios-formal/blob/e64189e15e2c2387b11350015b404b06cf20a669/ProjectKoios/Papers/SouzaMarzariVanderbilt2001/Initialization.lean#L241-L376) records the Gram identity (`SMV2001-INITIALIZATION-LEM-001`), identifies the SMV expression with symmetric orthonormalization of $Y$ (`-003`), proves $F_0^\dagger F_0=I$ (`-004`), and proves $F_0\sqrt S=Y$ (`-005`). The [proof dossier](https://github.com/eragasa/projectkoios-formal/blob/e64189e15e2c2387b11350015b404b06cf20a669/proofs/Papers/SouzaMarzariVanderbilt2001/SMV2001-INITIALIZATION-LEM-004-lowdin-initial-frame.tex) explains the source correspondence. These are exact results on supplied matrices. They neither check the numerical rank of captured data nor certify the owner's output.

### Synthetic controls and their exact oracles

Let $B=[e_1,ie_2,e_4]$, $U=\operatorname{diag}(i,1,-i)$, and

$$
R=\begin{bmatrix}2&i&0\\-i&2&0\\0&0&1\end{bmatrix},\qquad
T_+=BUR+e_3\begin{bmatrix}1&i&-1\end{bmatrix}.
$$

The $2\times2$ leading block of $R$ has eigenvalues $1,3$; the third eigenvalue is $1$. Thus $R$ is positive definite. The projection removes the $e_3$ term, so $A_+=UR$ and $S_+=R^2$, with nonzero imaginary off-diagonal entries in $S_+$. The exact expected frame is $F_{0,+}=BU$, and the expected projector is $BB^\dagger$. The non-real $B$ and $R$ expose a transpose in place of an adjoint; the distinct phases in $U$ make factor order observable. Comparing the ordered initialized frame to this oracle tests the specific Löwdin convention; it does not require matching arbitrary eigensolver gauges.

For the rejection control set

$$
T_-=T_+\operatorname{diag}(1,1,0)+e_3\begin{bmatrix}0&0&1\end{bmatrix}.
$$

These trials remain independent in the ambient space, but the third projected column vanishes. The exact projected Gram has rank two. The initializer must reject without emitting a frame or selecting a pseudoinverse, regularization, replacement trial, or null-space completion.

### Exact-root certificate — initialized-frame error

The two analytic bounds and their checkers are integrated in Project Koios Formal at `cab1641f4295c5dfad03cbe69fbc662005311946`. Dossier paths are relative to the Formal repository:

- `SMV2001-INITIALIZATION-THM-001` proves the exact-root residual bound below and is the mathematical basis for the rank-three regression. Dossier: `proofs/Papers/SouzaMarzariVanderbilt2001/SMV2001-INITIALIZATION-THM-001-exact-root-residual.tex`.
- `SMV2001-INITIALIZATION-THM-002` permits a nonzero square residual. It requires exact outer-frame orthonormality, an independently positive-definite overlap $S$, and a certified witness floor $R\succeq\rho I$ with $\rho>0$. It bounds frame error using both the reconstruction residual and $\|R^2-S\|_{\mathrm F}$. Dossier: `proofs/Papers/SouzaMarzariVanderbilt2001/SMV2001-INITIALIZATION-THM-002-approximate-root-residual.tex`. This extension is outside the Stage 1 acceptance rule.

The separate soundness theorem `NUMERICS-SMV-INIT-THM-001` applies to the checker on supplied logical binary64 words. The checker decodes the words exactly, checks $B^\dagger B=I$, and reconstructs $A,Y,S$ from the decoded inputs. Given a decoded candidate frame $\widehat F$ and a square-root witness $R$, it checks $R=R^\dagger$, $R\succeq\rho I$ for a certified $\rho>0$, and $R^2=S$ exactly. The positive fixture supplies an exact witness with $\rho=1$. For a nonnegative squared frame-error budget $b$, the checker requires $\|\widehat F R-Y\|_{\mathrm F}^2\le\rho^2 b$.

For $\eta=\rho\sqrt b$, acceptance gives

$$
\|\widehat F-F_0\|_{\mathrm F}
\le \frac{\|\widehat F R-Y\|_{\mathrm F}}{\rho}
\le \frac{\eta}{\rho}.
$$

Positivity identifies $R$ with $\sqrt S$. The checked exact identity $F_0R=Y$ then gives $(\widehat F-F_0)R=\widehat F R-Y$, and $\|R^{-1}\|_2\le 1/\rho$ yields the bound. This residual distinguishes the Löwdin frame from other orthonormal frames of the same span. A passing check bounds the error relative to the exact initializer for the decoded inputs; it does not prove exact orthonormality of $\widehat F$ at nonzero tolerance or establish physical fidelity.

The [version 1 replay receipt](fixtures/rank-three-exact-root-v1/README.md#replay-receipt) binds the KSD fixture bytes to the pinned Formal checker. The replay accepts the supplied exact frame at $b=0$, rejects the rank-deficient trials and first-column sign flip, and checks the perturbation at budgets $5/256$ (accept) and $4/256$ (reject). The fixture excludes approximate roots. The [pre-call protocol (LaTeX)](caller-verification.tex) defines the proposed pointwise entry point, capture boundary, synthetic rank floor and predeclared error budget. The [retained numerical execution](../executions/pointwise-rank-three-20261223t155837z/README.md) binds a separate numerical return to this fixture and records the rank-loss outcome.

## Stage 2 — one frozen-neighbor, unmixed outer-window step

After Stage 1 review, freeze neighboring projectors, comparison maps, nonnegative weights, and a current outer-window isometry $B_k$. Let $K$ be the resulting weighted sum of neighbor projectors represented in common current ambient coordinates. Select the leading retained eigenspace of $B_k^\dagger K B_k$ and lift it by $B_k$. Keep the neighbors fixed; they need not lie in the current window. Compare feasibility and local weighted spillage, using a projector comparison only where a cutoff gap fixes the selected subspace. [Formal `SMV2001-OUTERWINDOW-THM-001`](https://github.com/eragasa/projectkoios-formal/blob/e64189e15e2c2387b11350015b404b06cf20a669/ProjectKoios/Papers/SouzaMarzariVanderbilt2001/OuterWindow.lean#L269-L304) matches this constrained step.[^souza2001] The Lean theorem proves the exact constrained minimizer under its stated assumptions. The [draft rank-three fixture protocol](fixtures/frozen-window-rank-three/protocol.tex) and its [exact matrix data](fixtures/frozen-window-rank-three/fixture.json) specify one gapped case with a unique maximizing projector and one tied case with distinct equal-score projectors. Both use a four-direction window, and one neighbor extends outside it. The [exact Lean replay](fixtures/frozen-window-rank-three/README.md) checks the compressed spectra, scores, distinct feasible projectors and exterior component on the pinned fixture bytes. The standalone fixture documents preserve the pre-call protocol and exact-oracle replay. The separate [retained numerical execution](../executions/frozen-window-20261223t190322z/README.md) records the selector returns and checks them against those thresholds. The [source citation addendum](../executions/frozen-window-20261223t190322z-formal-caac171e/README.md) records the corrected Formal revision without claiming a new replay. This stage adds no mixing, inner-window enforcement, repeated iterations, convergence, or spread-localization claim.

## Stage 3 — localization, reconstruction, and external comparison

After separate review, freeze the gauge-localization objective, reciprocal sampling and sewing, and the hopping transform and reconstruction conventions. First check reconstruction from the complete hopping inventory. For any subsequent QE/Wannier90 comparison, pin exact tool versions and input artifacts, windows, projections, mesh and neighbor weights, units and energy zero. Compare retained projectors in common coordinates, spreads under the same convention, and operator matrices after declared gauge alignment. Near degeneracies, compare the declared invariant subspaces rather than raw eigenvectors. Record separately representation consistency, mesh or discretization effects, and fidelity to the chosen physical parent. Agreement with Wannier90 is not a qualification of that parent or a material validation claim.

The existing [C6-B20-W21 bulk-silicon evidence](../../../Si/bulk/evidence-crosswalk.md) is an optional later comparator subject to asset authentication and separate authority. It is not needed for Stages 1–2, and this protocol supplies no accepted silicon gap, mass, or parent qualification.

## Bibliography

[^souza2001]: I. Souza, N. Marzari, and D. Vanderbilt, “Maximally localized Wannier functions for entangled energy bands,” *Physical Review B* **65**, 035109, [DOI: 10.1103/PhysRevB.65.035109](https://doi.org/10.1103/PhysRevB.65.035109); inspected [arXiv:cond-mat/0108084v1](https://arxiv.org/abs/cond-mat/0108084v1), §§III.C–D, eqs. (19)–(23), PDF pp. 4–5.
[^lowdin1950]: P.-O. Löwdin, “On the non-orthogonality problem connected with the use of atomic wave functions in the theory of molecules and crystals,” *Journal of Chemical Physics* **18**, 365–375 (1950), eqs. (15)–(17), p. 367, [DOI: 10.1063/1.1747632](https://doi.org/10.1063/1.1747632).
