# What do Γ and X determine about diamond hopping and curvature?

In the synthetic two-shell model below, four signed entries at Γ and X
identify four `pp` strengths. A further interaction between opposite sites
can make that inverse ambiguous. Even equality of the **entire** Γ matrix
does not fix the sign of a band group's mean curvature.

These are [A3 and A4](../development-plan.md#proposed-operator-reduction-work-packages)
controls for the [atom-to-bulk design](../protocol/decisions/atom-to-bulk-operator-reduction.md),
not a fit, a material prediction or a way around the S110 rank failure.
They use the [diamond model conventions](../../../../docs/architecture/v3/ksdft2effmass/model_systems/slater_koster/numerics.md):
spinless orthonormal orbitals, fixed Cartesian $p$ frames, origin site A,
quarter site B, positive Fourier phase and zero onsite energies. Unless stated
otherwise all interactions except the specified `pp` terms are zero.

## A3 — Which observations distinguish two shells?

Use the ordinary-cell gauge, with phase $\exp(2\pi i q\cdot R)$ for a primitive
translation $R$. The four unknowns in eV are $(u_1,v_1,u_2,v_2)$, the $\sigma$
and $\pi$ strengths of each shell. The first shell joins A to B. The twelve
second neighbors of A belong to A, so their contributions cannot enter AB.
The same separation holds for B and its neighbors. An unknown onsite $p$
energy would add another column to the AA observations.

For the synthetic $a=4$ Å cell, take primitive reciprocal coordinates $\Gamma=(0,0,0)$, $X=(1/2,1/2,0)$ and
$G=(1/8,1/4,1/3)$. Here $G$ labels a generic sample, not a reciprocal vector.
For the first shell, the four $yz$ signs are $(+,-,-,+)$ for translations
$0,-a_1,-a_2,-a_3$. Thus with $z_j=\exp(-2\pi i q_j)$ the AB $yz$ entry is
$(u_1-v_1)(1-z_1-z_2+z_3)/3$. For AA $xy$, the two pairs of opposite FCC
bonds in the $xy$ plane give $(u_2-v_2)[\cos(2\pi q_2)-\cos(2\pi(q_1-q_3))]$.
At X the eight second neighbors with nonzero $x$ displacement have phase
$-1$ and the other four have phase $+1$, giving AA $xx=-4u_2$.

As a separate control, allow one additional strength $w$ in eV. Take the
first-shell unit-channel combination $2B_{1\sigma}-B_{1\pi}$ and translate
half of its coefficients by $+2a_1$ and half by $-2a_1$. Its symbol is the
original combination times $\cos(4\pi q_1)$. This preserves Hermitian reverses
but selects a particular primitive axis. It is **not** a symmetry-complete
third shell or a new interaction in the production model.

The dimensionless rows below map eV to eV. Drop the last column for the
four-parameter model. Write $j=(1+\sqrt{2}/2-\sqrt{3}/2)/3$ and
$k=(\sqrt{2}-\sqrt{6})/4$.

| Signed observation | $u_1$ | $v_1$ | $u_2$ | $v_2$ | $w$ |
|---|---:|---:|---:|---:|---:|
| Γ real AB $xx$ | 4/3 | 8/3 | 0 | 0 | 0 |
| Γ real AA $xx$ | 0 | 0 | 4 | 8 | 0 |
| X real AB $yz$ | 4/3 | −4/3 | 0 | 0 | 4 |
| X real AA $xx$ | 0 | 0 | −4 | 0 | 0 |
| G imaginary AB $yz$ | $j$ | $-j$ | 0 | 0 | 0 |
| G real AA $xy$ | 0 | 0 | $k$ | $-k$ | 0 |

Use equal row weights and Euclidean norms in these coordinates. For each
selected matrix $M$ the table gives the rank and $\kappa_+=\sigma_1/\sigma_r$
from its nonzero singular values, equivalently the square root of the ratio
of the largest to smallest positive eigenvalues of $MM^\mathsf T$. This is
conditioning **on the observable subspace**. A finite ratio does not give a
unique inverse if a null direction remains. Row choices and rescaling matter.

| Observations | Unknowns | Rank | Basis of the right kernel | $\kappa_+$ |
|---|---:|---:|---|---:|
| Γ | 4 | 2 | $(2,-1,0,0)$, $(0,0,2,-1)$ | 3.000000 |
| Γ, X | 4 | 4 | none | 5.269316 |
| Γ, G | 4 | 4 | none | 25.762342 |
| Γ, X | 5 | 4 | $(2,-1,0,0,-1)$ | 3.121069 |
| Γ, X, imaginary AB $yz$ at G | 5 | 5 | none | 26.689324 |

For example, $(3,-1,2,-2,1)$ and $(5,-2,2,-2,0)$ give the same Γ and X
matrices: the translation factor is one at both points. At G the factor is
zero. The second vector gives an imaginary AB $yz$ entry $3j$ eV larger
than the first. The inverse
checks withhold $Q=(1/4,1/4,1/4)$ from every solve. There the translation
factor is $-1$, AB $xy$ is $(1+i)[(u_1-v_1)/3-w]$ and AA $xy$ is $v_2-u_2$.
These checks require signed entries in the stated gauge, not band energies.

## A4 — Does the Γ matrix fix curvature?

Keep only the first shell and take $(u_1,v_1)=(1,1)+(2\delta,-\delta)$ in eV,
where $\delta$ denotes the numerical shift in eV. The common Γ block is
$gI_3$ with $g=4$ eV. The X contrast is $x=4\delta$ eV. Choose the synthetic
lattice parameter $a=8$ Å so that the Cartesian bond projection $d=a/4=2$ Å
is distinct from the primitive projection $a/2$. For Cartesian wave number
$k$ along $x$, use $q=(ak/(4\pi),ak/(4\pi),0)$ and $t=dk$.

In the **full-center gauge**, the four bond phases give the AB block

$$
B(k)=g\cos t\,I_3+i x\sin t\,S,\qquad
S=e_y e_z^{\mathsf T}+e_z e_y^{\mathsf T}.
$$

The six $p$ levels are the singular values of $B$ and their negatives;
the remaining four levels are zero. For $|k|\le 1/64$ Å$^{-1}$ the three
positive levels are separated from the rest by at least $4\cos(1/32)>3.99$
eV. They coincide at Γ. Use their mean, which does not depend on the choice
of eigenvectors in the degenerate space. With $b=(x/g)^2-1$ it is

$$
\bar E(k)=\frac{g}{3}\left[\cos t+2\sqrt{1+b\sin^2 t}\right],\qquad
\bar E''(0)=-gd^2+\frac{2x^2 d^2}{3g}.
$$

The first term is the mean of $H''$ in the upper Γ frame $(A+B)/\sqrt2$.
The slope into the lower frame $(A-B)/\sqrt2$ is $ixdS$. The interband term
is twice its squared Frobenius norm divided by the gap $2g$ and by three.
No term couples to the zero-energy orbitals. The split refers to this gauge;
the cluster mean itself is gauge invariant.

| Shift (eV) | Signed imaginary $yz$ slope (eV Å) | Direct (eV Å²) | Interband (eV Å²) | Mean curvature (eV Å²) |
|---:|---:|---:|---:|---:|
| 0 | 0 | −16 | 0 | −16 |
| −1 | −8 | −16 | 32/3 | −16/3 |
| 1 | 8 | −16 | 32/3 | −16/3 |
| 2 | 16 | −16 | 128/3 | 80/3 |

Opposite contrasts can have identical axial spectra and opposite signed
operator slopes. Changing the contrast magnitude can even reverse the mean
curvature without changing any Γ entry. This is not an individual band mass.

### Finite-step checks

For centered operator differences at step $h$, the slope has the factor
$\operatorname{sinc}(dh)$ and the direct term has $\operatorname{sinc}^2(dh/2)$,
where $\operatorname{sinc}(t)=\sin(t)/t$. Their finite-step interband and
direct terms need not sum to the spectral difference at finite $h$.

The spectral test instead differences the three-level mean at $h=1/64$ and
$1/128$ Å$^{-1}$ and compares with the formula for $\bar E$. The absolute
bias relative to the derivative is at most

$$
\frac{gd^4h^2}{3}\left[\frac{1}{12}+2\left(\frac{|b|}{3}+b^2\right)\right].
$$

The cosine remainder supplies $1/12$. For each transverse root use
$|\sin^2 t-t^2|\le t^4/3$ and
$2(\sqrt{1+y}-1)=y-y^2/(1+\sqrt{1+y})^2$ with $y=b\sin^2 t$.
The tests keep the binary64 roundoff allowance separate from this analytical
bound. They do not certify an eigensolver error bound.

Run the [A3](../../../../python/tests/ksdft2effmass/model_systems/slater_koster/model/test__DiamondSp3sStarModel__linear_hopping_bloch__two_shell_pp_identifiability.py)
and [A4](../../../../python/tests/ksdft2effmass/model_systems/slater_koster/model/test__DiamondSp3sStarModel__hamiltonian_at__gamma_cluster_curvature.py)
checks from the repository root in the locked Python environment:

```console
python -m pytest -q python/tests/ksdft2effmass/model_systems/slater_koster/model/ -k 'linear_hopping_bloch or gamma_cluster_curvature'
```
