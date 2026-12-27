---
author: Eugene Joseph M. Ragasa
author-email: eugene@projectkoios.com
header-includes:
  - |
    \usepackage{amsthm}
    \newtheorem{theorem}{Theorem}
    \newtheorem{corollary}[theorem]{Corollary}
    \theoremstyle{definition}
    \newtheorem{definition}[theorem]{Definition}
---

# Verifying initialization and frozen-window selection in a finite-rank Wannier construction

## Abstract

We distinguish verification of an ordered initialization frame from verification of a retained range in a frozen outer window. We state the matrix contracts, derive the control implications, and give the exact-root and frozen-window theorems before describing the numerical evidence.

## 1. Definitions

Initialization depends on trial order. Frozen selection depends on the overlap score of a range; a basis for that range need not be unique. We use finite complex matrices in declared common coordinates. The dagger denotes the adjoint. For Hermitian matrices, $X\succeq Y$ means that $X-Y$ is positive semidefinite. We write $\|M\|_{\mathrm F}^2=\sum_{ij}|M_{ij}|^2$ for the squared Frobenius norm and $\|M\|_2$ for the operator norm induced by the Euclidean vector norm.

\begin{definition}[Projected trials and the ordered reference frame]\label{def:projected-trials}
Let $1\leq r\leq m\leq d$. An outer-window frame $B\in\mathbb C^{d\times m}$ satisfies $B^\dagger B=I_m$. Let $T\in\mathbb C^{d\times r}$ contain ordered trials in the same ambient coordinates. Define the projected coefficients $A$, the projected trials $Y$, and their Gram matrix $S$ by
$$
A=B^\dagger T,\qquad Y=BA,\qquad S=A^\dagger A=Y^\dagger Y.
$$
When $A$ has full column rank, the ordered Löwdin reference is $F_0=YS^{-1/2}$, where $S^{-1/2}$ is the inverse of the positive square root of $S$.
\end{definition}

The symmetric orthonormalization is Löwdin's construction; Souza, Marzari, and Vanderbilt apply it to the projected trials. Their overlap is the full Gram $S$, corresponding to $I+S$ in Löwdin's notation.[^lowdin1950][^souza2001]

\begin{definition}[Exact-root checker data]\label{def:init-matrix-conditions}
Supply $B,T$ as in Definition~\ref{def:projected-trials}, a candidate $\widehat F\in\mathbb C^{d\times r}$, and a root witness $R\in\mathbb C^{r\times r}$ in trial coordinates. The executable checker requires valid finite binary64 word pairs for all four matrices; the following identities concern their exact decodings. For a supplied factor $L\in\mathbb Q(i)^{k\times r}$ and $\rho\in\mathbb Q$, the matrix conditions are
$$
B^\dagger B=I_m,\qquad \rho>0,\qquad R^2=S,\qquad R-\rho I_r=L^\dagger L.
$$
The factor supplies $R=R^\dagger$ and $R\succeq\rho I_r$. Define $D=\|\widehat F R-Y\|_{\mathrm F}^2$. The budget $b$ is a prescribed rational bound on the squared frame error. The checker compares the rational reconstruction residual with $\rho^2 b$ and requires $b\geq0$; neither comparison is part of the matrix conditions.
\end{definition}

These are Lean's `MatrixConditions` (`DEF-006`) and `reconstructionPower` (`DEF-007`). The paper's $r$ is Lean's `n`; the short IDs below have prefix `NUMERICS-SMV-INIT-`.[^formal-initialization-controls] The predicates do not assert existence of representable roots, factors, or frames. The Lean statements permit empty dimensions; the controls here use positive $r$.

\begin{definition}[Frozen-window objective]\label{def:frozen-objective}
Let $1\leq r\leq m\leq d$, let $B\in\mathbb C^{d\times m}$ have orthonormal columns, and fix a finite family of ambient orthogonal projectors $P_j\in\mathbb C^{d\times d}$ in the same coordinates. For weights $w_j\geq0$ define
$$
Z=B^\dagger\Bigl(\sum_j w_jP_j\Bigr)B,\qquad
s(C)=\operatorname{Re}\operatorname{tr}(C^\dagger ZC),\qquad C\in\mathbb C^{m\times r}.
$$
A feasible coefficient frame satisfies $C^\dagger C=I_r$ and lifts to $F=BC$. Let $s_*$ be the maximum score over feasible frames. If $r<m$, the cutoff gap is $\lambda_r(Z)-\lambda_{r+1}(Z)$, with eigenvalues in decreasing order. For the same-rank, normalized-weight spillage convention, each neighbor has rank $r$, $\sum_j w_j=1$, and the local weighted spillage of $F$ is $\sum_j w_j\bigl(r-\operatorname{Re}\operatorname{tr}(F^\dagger P_jF)\bigr)$.
\end{definition}

\begin{definition}[Frozen-window certificate data]\label{def:frozen-certificate}
Use the dimensions and compressed score of Definition~\ref{def:frozen-objective}. Let $\widehat C\in\mathbb C^{m\times r}$ be the decoded coefficient matrix. Its Gram defect is $g=\|\widehat C^\dagger\widehat C-I_r\|_{\mathrm F}$. When the fixture supplies a reference projector $Q_*$, the frame-product deviation is $\|\widehat C\widehat C^\dagger-Q_*\|_{\mathrm F}$. The frame product itself need not be an orthogonal projector.

The checker takes valid finite words for $B$, the $P_j$, and $\widehat C$, and nonnegative rational weights. It checks the outer Gram and neighbor projector identities. Supplied rational complex witnesses $W\in\mathbb Q(i)^{r\times m}$ and $P\in\mathbb Q(i)^{m\times m}$ must satisfy
$$
W\widehat C=I_r,\qquad \widehat C W=P=P^\dagger.
$$
For its score bound it checks a rational shift $\sigma$ and rational complex factors $L_+,L_-$ with $m$ columns, satisfying $Z=\sigma I_m+L_+^\dagger L_+-L_-^\dagger L_-$. Define
$$
\ell=\operatorname{Re}\operatorname{tr}(PZ),\qquad U=\sigma r+\operatorname{Re}\operatorname{tr}(L_+^\dagger L_+).
$$
The prescribed nonnegative rational budgets $\tau_G,\tau_s$ bound $g^2$ and $|s(\widehat C)-\ell|+(U-\ell)$, respectively. Neither normalization of the weights nor equal neighbor ranks are part of this checker.
\end{definition}

## 2. Corollaries

\begin{corollary}[Zero reconstruction residual]\label{cor:init-zero-residual}
Under Definition~\ref{def:init-matrix-conditions}, $D=0$ is sufficient for acceptance at $b=0$ (\texttt{LEM-011}).
\end{corollary}

\begin{proof}
All matrix conditions already hold, and $0\leq b$ and $D\leq\rho^2b$ hold with equality at zero.
\end{proof}

\begin{corollary}[Projected rank loss]\label{cor:init-rank-loss}
If $\operatorname{rank}A<r$, the exact-root checker rejects (\texttt{LEM-005}). The control can additionally require $\operatorname{rank}T=r$ to isolate rank loss after projection.
\end{corollary}

\begin{proof}
Rank loss makes $S=A^\dagger A$ singular. The positive floor makes $R$ invertible, so $R^2=S$ cannot hold. If $m=d$ and $B$ is unitary, $B^\dagger T$ has the rank of $T$, so the control with independent ambient trials cannot occur in a full ambient window.
\end{proof}

\begin{corollary}[Wrong frame and strict residual rejection]\label{cor:init-wrong-frame}
With the same admissible source and root data, $\widehat F\ne F_0$ forces rejection at $b=0$, even if the Gram matrix and projector of the candidate agree with the reference (\texttt{LEM-007}). For valid words, a strict violation $D>\rho^2b$ also forces rejection (\texttt{LEM-008}).
\end{corollary}

\begin{proof}
At zero budget, acceptance would give $\widehat F R=Y$ and hence $\widehat F=YR^{-1}=F_0$, since the positive root is $R=\sqrt S$. A strict violation fails the residual comparison directly.
\end{proof}

\begin{corollary}[Inclusive tolerance boundary]\label{cor:init-boundary}
With fixed data satisfying Definition~\ref{def:init-matrix-conditions} and preset rational budgets $0\leq b_-<b_+$, the equality $D=\rho^2b_+$ implies acceptance at $b_+$ and rejection at $b_-$ (\texttt{LEM-009/010}).
\end{corollary}

\begin{proof}
The comparison is inclusive at $b_+$. Since $\rho>0$, one has $D=\rho^2b_+>\rho^2b_-$. Only the budget field changes. The equality is a condition on the prescribed control, not a tolerance chosen after reading a return.
\end{proof}

## 3. Theorems

\begin{theorem}[Exact-root acceptance and frame-error bound]\label{thm:init-acceptance}
A supplied exact-root certificate is accepted if and only if Definition~\ref{def:init-matrix-conditions} holds, $b\geq0$, and $D\leq\rho^2b$. On acceptance, $S\succ0$ and $\operatorname{rank}A=r$. The ordered reference satisfies $F_0^\dagger F_0=I_r$ and $F_0R=Y$, and the decoded candidate satisfies
$$
\|\widehat F-F_0\|_{\mathrm F}
\leq \frac{\|\widehat F R-Y\|_{\mathrm F}}{\rho},\qquad
\|\widehat F-F_0\|_{\mathrm F}^2\leq b.
$$
\end{theorem}

\begin{proof}
The checker equivalence and interpretation of its rational residual as $D$ are \texttt{LEM-001/002}. The positive floor and $R^2=S$ give $S\succ0$ and full projected rank (\texttt{LEM-003/004}). Since $R=\sqrt S$ and $S=Y^\dagger Y$, one obtains $F_0R=Y$ and $F_0^\dagger F_0=I_r$ (\texttt{LEM-006}). Then $\widehat F-F_0=(\widehat F R-Y)R^{-1}$ and $\|R^{-1}\|_2\leq1/\rho$, giving the bound by submultiplicativity. The squared frame-error guarantee is the original \texttt{NUMERICS-SMV-INIT-THM-001}.
\end{proof}

The [Lean source construction](https://github.com/eragasa/projectkoios-formal/blob/e64189e15e2c2387b11350015b404b06cf20a669/ProjectKoios/Papers/SouzaMarzariVanderbilt2001/Initialization.lean#L241-L376) supplies the Gram and reconstruction identities and the Löwdin correspondence (`SMV2001-INITIALIZATION-LEM-001/003/004/005`). The [proof dossier](https://github.com/eragasa/projectkoios-formal/blob/e64189e15e2c2387b11350015b404b06cf20a669/proofs/Papers/SouzaMarzariVanderbilt2001/SMV2001-INITIALIZATION-LEM-004-lowdin-initial-frame.tex) documents orthonormality of the reference. The bound at nonzero tolerance does not make $\widehat F$ exactly orthonormal. A separate checker (`NUMERICS-SMV-INIT-THM-002`) permits an inexact root by bounding the square residual and checking positive definiteness of $S$ independently.

\begin{theorem}[Frozen-window score maximum]\label{thm:frozen-score}
Under Definition~\ref{def:frozen-objective}, the leading $r$ eigenvectors of $Z$ form a feasible maximizing frame, and $s_*=\sum_{i=1}^{r}\lambda_i(Z)$. Under the same-rank, normalized-weight convention its lift minimizes weighted spillage among orthonormal frames in the current window. The minimum is $r-s_*$.
\end{theorem}

\begin{proof}
The Ky Fan trace bound in the window gives $s(C)\leq\sum_{i=1}^r\lambda_i(Z)$ for each feasible $C$, with equality for a leading eigenframe. The lift preserves orthonormality. The spillage expression in Definition~\ref{def:frozen-objective} equals $r-s(C)$ by $F=BC$ and the unit weight sum, so a score maximizer is a spillage minimizer.
\end{proof}

The trace maximum uses the matrix Ky Fan theorem `MATH-MATRIX-SPECTRAL-THM-001` and does not require equal neighbor ranks.[^formal-kyfan] The same-rank spillage comparison is [`SMV2001-OUTERWINDOW-THM-001`](https://github.com/eragasa/projectkoios-formal/blob/e64189e15e2c2387b11350015b404b06cf20a669/ProjectKoios/Papers/SouzaMarzariVanderbilt2001/OuterWindow.lean#L269-L304); its value is `SMV2001-OUTERWINDOW-LEM-005`. This is a single frozen step and makes no uniqueness assertion at a cutoff tie.

\begin{theorem}[Frozen-selection certificate soundness]\label{thm:frozen-certificate}
If the frozen-selection checker accepts the supplied data of Definition~\ref{def:frozen-certificate}, then $P$ is the rank-$r$ orthogonal projector onto the range of $\widehat C$, $g^2\leq\tau_G$, and $\ell\leq s_*\leq U$. The raw score satisfies $|s(\widehat C)-q|\leq\tau_s$ for every $q\in[\ell,U]$. If $\ell=U$, the range of $\widehat C$ is exactly optimal and $|s(\widehat C)-s_*|\leq\tau_s$.
\end{theorem}

\begin{proof}
The equations $P=\widehat C W$ and $W\widehat C=I_r$ give $P^2=P$ and $P\widehat C=\widehat C$; together with $P=P^\dagger$ they give the asserted rank and range. The Gram bound is checked directly. For every rank-$r$ orthogonal projector $Q$ in the window, the dual decomposition gives $\operatorname{Re}\operatorname{tr}(QZ)\leq U$: the lower factor contributes a nonpositive term and the upper-factor term is bounded by $\operatorname{Re}\operatorname{tr}(L_+^\dagger L_+)$ since $0\preceq Q\preceq I_m$. An orthonormal basis of $\operatorname{ran}P$ gives a feasible coefficient frame $C_P$. Since $C_PC_P^\dagger=P$, cyclicity of trace gives $s(C_P)=\ell$, so $\ell\leq s_*$. For any $q\in[\ell,U]$, the triangle inequality and the checked budget give
$$
|s(\widehat C)-q|\leq |s(\widehat C)-\ell|+(U-\ell)\leq\tau_s.
$$
If $\ell=U$, the interval contains only $s_*$, and $P$ attains that score.
\end{proof}

The checker theorem is `NUMERICS-FROZEN-SELECTION-THM-001` (`Certificate.check_sound`). It proves statements about the decoded inputs and supplied witnesses. A bound on the Gram defect or raw score does not certify the backend arithmetic or equate the frame product with $P$.

## 4. Numerical evidence

### Initialization fixture and observed caller outcomes

The [rank-three fixture and Lean replay](../../../../calculations/finite_complex_rankN/wannier_validation/research_protocol/fixtures/rank-three-exact-root-v1/README.md) instantiate the corollaries with exact binary64 words in a four-dimensional ambient space. The checker accepted the exact reference at zero budget and rejected both the dependent projected trials and a sign-flipped frame with unchanged projector. A perturbed candidate at $\rho=1$ was accepted at the preset budget $5/256$ and rejected at $4/256$.[^formal-smv]

The [separate pointwise initializer execution](../../../../calculations/finite_complex_rankN/wannier_validation/executions/pointwise-rank-three-20261223t155837z/README.md) used the preset numerical rank floor $1/2$. One call returned an ordered frame; Lean checked its unchanged bytes against the squared frame-error budget $2^{-80}$ with $\rho=1$. The other call reported projected rank loss without returning a frame. This is an observed caller decision, separate from rejection by the exact-root control.

### Captured frames and independent checks

The [captured cases](../../../../calculations/finite_complex_rankN/wannier_validation/executions/frozen-window-20261223t190322z/inputs/precall-packet/inputs/cases.json) use $d=5$, $m=4$, $r=3$ and two rank-three neighbors $P_u,P_v$. Their weights are $(3/4,1/4)$ and $(1/2,1/2)$; their exact cutoff gaps are $1/2$ and $0$, respectively. The pinned `FrozenOuterWindowSelector.execute` ran once per case, with an injected NumPy Hermitian eigensolver. The [capture receipt](../../../../calculations/finite_complex_rankN/wannier_validation/executions/frozen-window-20261223t190322z/results/original-execution/run/capture.json) binds the two unchanged frames $\widehat C$ as row-major real/imaginary binary64 words, 192 bytes per frame.[^stage-two-record]

The [independent rational verifier](../../../../calculations/finite_complex_rankN/wannier_validation/executions/frozen-window-20261223t190322z/inputs/precall-packet/sources/verify_window.py) recomputes $Z$ from the declared fixture inputs. This exact operator is derived data, not a captured backend buffer. The verifier checks the Gram defect $\|\widehat C^\dagger\widehat C-I_3\|_{\mathrm F}$ and the absolute score error $|s(\widehat C)-s_*|$. At the gapped cutoff it also checks the Frobenius deviation $\|\widehat C\widehat C^\dagger-Q_*\|_{\mathrm F}$ from the authored coefficient-space reference projector $Q_*=B^\dagger P_u B$. The frame product need not be a projector. Each applicable tolerance is $2^{-36}$; the two norm tests compare squared values with $2^{-72}$.

| Case | Exact $s_*$ | Gram defect | Absolute score error | Frame-product deviation |
|:-----|:-----------:|------------:|---------------------:|------------------------:|
| Gapped | $21/8$ | $1.773\times10^{-16}$ | $1.330\times10^{-16}$ | $1.773\times10^{-16}$ |
| Tied | $9/4$ | $0$ | $0$ | Not applicable |

Both frames meet the [fixture tolerances](../../../../calculations/finite_complex_rankN/wannier_validation/executions/frozen-window-20261223t190322z/results/original-execution/verification/pair.json). Nonzero errors are rounded for display; the tied zeros are exact for the decoded words. At the tie there are distinct maximizing ranges, so no reference-projector comparison applies.

### Exact range and score witnesses

The [Lean replay](../../../../calculations/finite_complex_rankN/wannier_validation/executions/frozen-window-20261223t190322z/verification/historical-consumer-replay/ReplayKSD.lean) embeds the original KSD frame words. Independent word readback matched the Lean literals to the saved files. The kernel proves statements about those literal matrices; it does not verify file I/O or how the producer obtained the frames. For a decoded candidate $\widehat C\in\mathbb C^{m\times r}$, the checker verifies $W\widehat C=I_r$ for a supplied left inverse $W\in\mathbb C^{r\times m}$ and $P=\widehat C W=P^\dagger$ for the supplied $P\in\mathbb C^{m\times m}$. Thus $P$ is the exact rank-$r$ orthogonal projector onto the decoded column range, even when the frame is not exactly orthonormal. The checker also verifies an upper bound on the score of any feasible range. For the gapped and tied cases, the exact scores $\operatorname{Re}\operatorname{tr}(PZ)$ and their upper bounds equal $21/8$ and $9/4$, respectively. These equalities certify optimality of each range without relying on the numerical eigensolver’s gap estimate. Separate replay claims check the rounded-frame bounds in the table, including the deviation of $\widehat C\widehat C^\dagger$ from $Q_*$ in the gapped case.[^stage-two-formal]

## 5. Scope and outlook

Neither the pointwise initializer execution nor the two frozen selections tests a mesh caller. The frozen selections use fixed neighbors and do not establish convergence of coupled window updates. These input-specific checks do not establish general eigensolver or runtime-arithmetic correctness, or the physical adequacy of a material or window choice.

A later comparison on matched inputs would check hopping reconstruction before truncation and compare retained projectors, spreads under the same convention, and gauge-aligned operator matrices with a pinned Wannier90 result. No such comparison is reported here. The [research protocol](../../../../calculations/finite_complex_rankN/wannier_validation/research_protocol/index.md) and the [trial-overlap derivation](../../../../calculations/finite_complex_rankN/wannier_validation/research_protocol/projected-trial-overlap.md) give the proposed checks and their scope.

## Bibliography

[^formal-initialization-controls]: Project Koios Formal [commit `1ccaaacdc8338b15ea8a9bada7e1703960a63a37`](https://github.com/eragasa/projectkoios-formal/commit/1ccaaacdc8338b15ea8a9bada7e1703960a63a37), module [`ProjectKoios/Numerics/Certificates/SMVInitializationControls.lean`](https://github.com/eragasa/projectkoios-formal/blob/1ccaaacdc8338b15ea8a9bada7e1703960a63a37/ProjectKoios/Numerics/Certificates/SMVInitializationControls.lean#L132-L345) (SHA-256 `ff758d8fac5d2337888da26fbbb49676cd5c41f3454726f0cf47940a764b2441`). The declarations are under `ProjectKoios.Numerics.Certificates.SMVInitialization.Certificate` and are indexed in the [proof-support map](https://github.com/eragasa/projectkoios-formal/blob/1ccaaacdc8338b15ea8a9bada7e1703960a63a37/docs/architecture/lean/ProjectKoios/Numerics/Certificates/SMVInitializationControls.md) at that commit. The two definitions and eleven supporting lemmas concern supplied matrices. They add no numerical result and are separate from the earlier replay records.
[^formal-kyfan]: Project Koios Formal [commit `1ccaaacdc8338b15ea8a9bada7e1703960a63a37`](https://github.com/eragasa/projectkoios-formal/commit/1ccaaacdc8338b15ea8a9bada7e1703960a63a37), [`ProjectKoios/Mathematics/ForMathlib/Analysis/Matrix/KyFan.lean`](https://github.com/eragasa/projectkoios-formal/blob/1ccaaacdc8338b15ea8a9bada7e1703960a63a37/ProjectKoios/Mathematics/ForMathlib/Analysis/Matrix/KyFan.lean#L186-L219), `re_trace_compression_le_leadingEigenframe` (`MATH-MATRIX-SPECTRAL-THM-001`) and `leadingEigenframe_score`.
[^stage-two-record]: The [Stage 2 execution record](../../../../calculations/finite_complex_rankN/wannier_validation/executions/frozen-window-20261223t190322z/README.md), retained in KSD commit `3093601aa5638a2428a07d5dacd688e563e172cf`, preserves the pre-call packet, captured frames and verification reports. Its [pre-call plan](../../../../calculations/finite_complex_rankN/wannier_validation/executions/frozen-window-20261223t190322z/inputs/precall-packet/plan.json) records [operator-reduction revision `8d0ef5ee92f703685b7093ac5feee654a5be5711`](https://github.com/eragasa/projectkoios-operator-reduction/blob/8d0ef5ee92f703685b7093ac5feee654a5be5711/python/src/projectkoios/operators/reduction/outer_window/selection.py#L205-L225) as the selector source pin.
[^stage-two-formal]: [Isolated Lean replay record](../../../../calculations/finite_complex_rankN/wannier_validation/executions/frozen-window-20261223t190322z/verification/clean-checkpoint/checkpoint-citation.json): Formal [commit `6af285c4203f5da5debe14a69c7996626ee7f32b`](https://github.com/eragasa/projectkoios-formal/blob/6af285c4203f5da5debe14a69c7996626ee7f32b/ProjectKoios/Numerics/Certificates/FrozenSelection.lean#L250-L255), `Certificate.check_sound` (`NUMERICS-FROZEN-SELECTION-THM-001`). The [citation addendum](../../../../calculations/finite_complex_rankN/wannier_validation/executions/frozen-window-20261223t190322z-formal-caac171e/README.md) identifies corrected [commit `caac171e3ce2876e43cd9c2f15b2c3e51182ff1c`](https://github.com/eragasa/projectkoios-formal/commit/caac171e3ce2876e43cd9c2f15b2c3e51182ff1c), which has the same 269 owned Lean source files and lock pins. Attribution to the corrected checkpoint is by byte identity; the replay was not repeated there. The retained remote-availability fields record the status at addendum creation; both cited revisions are now public.

[^formal-smv]: Project Koios Formal [integration revision `cab1641f4295c5dfad03cbe69fbc662005311946`](https://github.com/eragasa/projectkoios-formal/commit/cab1641f4295c5dfad03cbe69fbc662005311946). Checker and soundness: [`ProjectKoios/Numerics/Certificates/SMVInitialization.lean`](https://github.com/eragasa/projectkoios-formal/blob/cab1641f4295c5dfad03cbe69fbc662005311946/ProjectKoios/Numerics/Certificates/SMVInitialization.lean) (`Certificate.check_sound`, `ApproximateRootCertificate.check_sound`); literal controls: [`tests/lean/SMVInitializationCertificate.lean`](https://github.com/eragasa/projectkoios-formal/blob/cab1641f4295c5dfad03cbe69fbc662005311946/tests/lean/SMVInitializationCertificate.lean); integrated validation: [`docs/audit/trusted-base-audit.md#aud-val-229`](https://github.com/eragasa/projectkoios-formal/blob/cab1641f4295c5dfad03cbe69fbc662005311946/docs/audit/trusted-base-audit.md#aud-val-229); qualified historical record: [`docs/audit/wannier-isolated-history.md#wannier-val-203`](https://github.com/eragasa/projectkoios-formal/blob/cab1641f4295c5dfad03cbe69fbc662005311946/docs/audit/wannier-isolated-history.md#wannier-val-203). The recovered exact-root Lean test matches the SHA-256 recorded in isolated `AUD-VAL-203`: `6a17baa41d0022122f161208558252c638cf602ad5c2bc1894c38a822f14be51`. All 57 entries across the outer frame, root, full-rank and rank-deficient trial families, and reference frame in the current protocol for the linked rank-three fixture agree with the decoded Lean literals. The original KSD protocol draft cited by `AUD-VAL-203` has not been recovered; agreement with the current fixture does not establish identity with that draft. `AUD-VAL-229` records integrated Formal validation separately from the historical replay.
[^lowdin1950]: P.-O. Löwdin, “On the non-orthogonality problem connected with the use of atomic wave functions in the theory of molecules and crystals,” *Journal of Chemical Physics* **18**, 365–375 (1950), eqs. (15)–(17), p. 367, [DOI: 10.1063/1.1747632](https://doi.org/10.1063/1.1747632).
[^souza2001]: I. Souza, N. Marzari, and D. Vanderbilt, “Maximally localized Wannier functions for entangled energy bands,” *Physical Review B* **65**, 035109, [DOI: 10.1103/PhysRevB.65.035109](https://doi.org/10.1103/PhysRevB.65.035109); inspected [arXiv:cond-mat/0108084v1](https://arxiv.org/abs/cond-mat/0108084v1), §§III.C–D, eqs. (19)–(23), PDF pp. 4–5.
