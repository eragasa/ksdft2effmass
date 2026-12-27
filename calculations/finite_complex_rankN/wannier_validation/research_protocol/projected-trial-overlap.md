# From the SMV trial overlap to the initialization contract

**Pilot scope:** One source-to-code trace for the overlap $A$ in projected-trial Wannier initialization. This record identifies a local overlap implementation and specifies the downstream initialization checks. It does not report a physical calculation or a retained certificate. The IDs below identify the records independently of manuscript numbering.

<a id="smv.trial-overlap.physical"></a>

## Physical definition · `smv.trial-overlap.physical`

Fix a sampled wavevector $\mathbf k$ and its one-electron Bloch fiber $\mathcal H_{\mathbf k}$, equipped with the physical inner product for the chosen representation (conjugate-linear in the first slot). Let $(\psi_{m\mathbf k})_{m=1}^{N_{\mathbf k}}$ be the ordered orthonormal Bloch eigenstates selected by the outer energy window. Let $(g_n)_{n=1}^{N}$ be the ordered localized trial orbitals. In the source's common normalization, the trial-to-window overlap and projected trial are[^souza2001]

$$
A_{mn}(\mathbf k)=\langle\psi_{m\mathbf k},g_n\rangle,
\qquad
\phi_{n\mathbf k}=\sum_{m=1}^{N_{\mathbf k}}\psi_{m\mathbf k}\,A_{mn}(\mathbf k).
$$

The source writes $g_n$ as a localized orbital. A fiber-based implementation must identify how it obtains a trial representative $t_{n\mathbf k}\in\mathcal H_{\mathbf k}$ that gives the same overlaps in its convention; this record does not select a Bloch-sum normalization or assume that a real-space trial array is already a fiber coordinate vector. Rows of $A$ label window states and columns label trials. $A$ is an amplitude matrix, not a Hamiltonian or a Gram matrix. In the dimensionless amplitude convention used below it has no energy units; an energy reference enters through window membership, not through the overlap formula.

For a physical instance, retain the parent calculation identity, lattice and wavevector convention, spin sector or spinor convention, window bounds and energy reference, ordered state identifiers and frame gauge, trial identities and order, and the trial-to-fiber and inner-product conventions. The matrix checker cannot establish these facts from numeric entries alone. Stage 1 supplies synthetic coordinates instead; it establishes no physical instance of this definition.

<a id="smv.trial-overlap.coordinates"></a>

## Finite representation · `smv.trial-overlap.coordinates`

**Requires:** [`smv.trial-overlap.physical`](#smv.trial-overlap.physical) for a physical interpretation; a synthetic fixture may supply the finite objects without that interpretation.

In a common orthonormal ambient coordinate basis of dimension $D$, let $B\in\mathbb C^{D\times N_{\mathbf k}}$ contain the window states and $T\in\mathbb C^{D\times N}$ the trial representatives, preserving their orders. Taking the coordinate inner product column by column gives

$$
A=B^\dagger T,\qquad Y=BA=BB^\dagger T,\qquad
S=A^\dagger A=Y^\dagger Y \quad (B^\dagger B=I).
$$

$Y$ contains the projected trials in ambient coordinates; $S$ is their Gram matrix. If a common nonorthonormal basis has Gram matrix $M$, the corresponding overlap is $B^\dagger MT$. This pilot admits only orthonormal ambient coordinates. The relation between $T$ and the localized orbitals in the source must be established separately for a physical instance.

**Formal correspondence:** [`SMV2001-INITIALIZATION-DEF-001`, `trialProjectionCoefficients`](https://github.com/eragasa/projectkoios-formal/blob/eb025aafd5bb15ca2545373a96fd420b8ec4caae/ProjectKoios/Papers/SouzaMarzariVanderbilt2001/Initialization.lean#L135-L157) encodes $B^\dagger T$ (`trialOrbitals` is $T$ here). [`SMV2001-INITIALIZATION-LEM-001`, `projectedTrialFrame_gram_eq_overlap`](https://github.com/eragasa/projectkoios-formal/blob/eb025aafd5bb15ca2545373a96fd420b8ec4caae/ProjectKoios/Papers/SouzaMarzariVanderbilt2001/Initialization.lean#L237-L263) proves the Gram identity for exactly orthonormal $B$. These declarations do not select physical states or validate how trials were represented.

**Historical overlap-code correspondence (local, unpinned at that stage):** `ProjectedTrialOverlap.__init__` in `projectkoios-operator-reduction`, `python/src/projectkoios/operators/reduction/projected_trial/overlap.py` (also exported from `projectkoios.operators.reduction`), accepts ordered window and trial columns and returns the overlap through the immutable `rows` field of the constructed object. The constructor validates shape and finite scalar entries and computes $B^\dagger T$ with Python complex arithmetic. Common basis and window orthonormality are caller premises, and rank admission belongs to the initializer. The complex Stage 1 fixture verifies the overlap output in the library tests; it is not a replay of the KSD initializer or a certification of the constructor.

<a id="smv.initialization.contract"></a>

## Method contract · `smv.initialization.contract`

**Requires:** [`smv.trial-overlap.coordinates`](#smv.trial-overlap.coordinates). **Cites:** SMV equation (23) for the initialization $F_0=YS^{-1/2}$, using the inverse of the positive Hermitian square root.[^souza2001] The prescribed rank-loss rejection is a project requirement; the residual bound is a project derivation.

| Premise ID | Requirement on the method inputs or witness | How it is established for Stage 1 |
|---|---|---|
| `smv.initialization.common-coordinates` | $B$ and $T$ share an ordered orthonormal ambient basis and have the declared shapes. | Declare the basis and index order in the fixture; check shape and decode the supplied matrix entries. Shape alone does not establish the basis. |
| `smv.initialization.window-isometry` | $B^\dagger B=I$. | Check exact equality on the decoded inputs. |
| `smv.initialization.projected-full-rank` | $S\succ0$ for the projected trials. | Reconstruct $A,Y,S$ from $B,T$. On the positive fixture, check $R=R^\dagger$, $R^2=S$, and $R\succeq\rho I$ for a certified $\rho>0$. In the separate negative control, verify that the method rejects the rank-loss fixture without returning a frame. |
| `smv.initialization.returned-frame` | $\widehat F$ is the actual returned frame in the declared coordinate and column order. | Check the residual on those output values and retain their identity with the replay. This does not establish the property for every invocation. |

With the exact-root witness, the proposed certificate bounds $\|\widehat F-F_0\|_{\mathrm F}$ by a checked upper bound on $\|\widehat F R-Y\|_{\mathrm F}/\rho$. The bound concerns the exact initializer for the supplied finite inputs, not their physical fidelity. See the [Stage 1 protocol](index.md#stage-1--projected-trial-initialization) for the fixture, derivation, and rejection control.

**Trace status:** The pinned Lean initialization definitions and lemmas cover the exact finite construction. The [literal fixture replay](fixtures/rank-three-exact-root-v1/README.md) identifies the separate committed checker and its inputs. The overlap and pointwise initializer are identified at [`projectkoios-operator-reduction` revision `9c124e4bce98e8d5ea3f3d6bb30e184f3f6a1b73`](https://github.com/eragasa/projectkoios-operator-reduction/commit/9c124e4bce98e8d5ea3f3d6bb30e184f3f6a1b73). The [two-case numerical execution](../executions/pointwise-rank-three-20261223t155837z/README.md) supplies a NumPy SVD adapter, an observed rank-loss outcome, and a Lean check of the exact bytes returned on the full-rank input. It does not bind physical inputs or test the production caller.

## Bibliography

[^souza2001]: I. Souza, N. Marzari, and D. Vanderbilt, “Maximally localized Wannier functions for entangled energy bands,” *Physical Review B* **65**, 035109, [DOI: 10.1103/PhysRevB.65.035109](https://doi.org/10.1103/PhysRevB.65.035109). Inspected edition: [arXiv:cond-mat/0108084v1](https://arxiv.org/abs/cond-mat/0108084v1), §III.D, eqs. (22)–(23) and the definition of $A_{mn}$ immediately after eq. (22), PDF p. 5. Inspected PDF SHA-256: `212c45940705cbff3609926b112e1223eae97dce26c5ca44fc416a862ddb5463`.
