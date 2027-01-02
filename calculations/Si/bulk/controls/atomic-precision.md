# C1 V — when would another decimal place change the decision?

**Test the whole comparison before requesting a more precise field.** In the
invented examples below, one more place on a final column resolves more
cases than one more place on the earlier density. After that improvement,
uncertainty in the augmentation map matters more. In a separate screening
example, no finite number of decimal places resolves which branch applies at
a switch. The source of uncertainty that matters most depends on the claim.

These are sensitivity experiments, not a precision requirement for silicon.
They combine inputs isolated in the [rounding controls](atomic-rounded-records.md)
using the [uncertainty framework](atomic-uncertainty.md).
The models are separate, not one self-consistent atom. No native data,
solver, new output format or scientific acceptance limit is involved.
The 28 observation profiles give 6,992 comparisons across the three tables;
these reuse cases and are not independent samples.

## Counting rule

Use exact rational arithmetic, including the small quadratic terms. Round to
nearest at the indicated number $n$ of decimal places, ties to even. For each
display $z_n$ use $I_n(z)=[z_n-d_n,z_n+d_n]$, $d_n=10^{-n}/2$ in the stated
units. “Exact” gives a singleton. Use the same unrounded cases for every row
of a table, not one vote per distinct display. The verifier knows the model,
not the case index, the grid of possible answers or any hidden exact value
of an uncertain input. Even a constant displayed value has a rounding cell.

For an enclosure $[L,U]$ and illustrative maximum $T$, count pass for
$U\le T$, fail for $L>T$, otherwise unresolved. Check that each enclosure
contains its exact comparison. Counts describe this rule and these inputs,
not probabilities or the best outcome obtainable by every verifier.

## 1. Pseudo-state residual: column, energy or operator?

Take $S=\operatorname{diag}(4,1)$, $u=(1/2,y)^T$ in dimensionless
coordinates and, in Ry,

$$
H=\operatorname{diag}(4(p_0+h),p_0+K),\quad E=p_0+e,\qquad
p_0=-0.2,\quad K=10^5.
$$

The first coordinate is exact. Do not renormalize: the mass is $1+y^2$.
Use $e=2k\times10^{-9}$ Ry, $y=2j\times10^{-14}$ and $h=0$ for
$-12\le k\le12$, $0\le j\le12$ (325 integer pairs). The squared dual
residual and its illustrative maximum in Ry² are

$$
q=\|S^{-1/2}(H-ES)u\|^2=(h-e)^2+(K-e)^2y^2,\qquad T=10^{-16}.
$$

For **matched** levels take $a=-0.2001$ Ry and $d=a-E$. Intersect
$I_5(E)$, $I_5(a)-I_5(d)$ and $I_9(a)-I_8(d)$, subtracting by opposing
endpoints. **Direct 9** also intersects $I_9(E)$. Subtract $p_0$ to get
$[l,r]$ for $e$. These choices imitate the [matched fields](atomic-residual-feasibility.md);
the direct field is hypothetical. The large $K$ tests sensitivity and the
coordinate decimals do not represent a verified transformation of radial data.

Let $|h|\le b$ and $[v,w]$ be the range of $|y|$ in the coordinate cell.
Since $K>r$, valid endpoints are

$$
L=\max(0,l-b,-b-r)^2+(K-r)^2v^2,\qquad
U=(\max(|l|,|r|)+b)^2+(K-l)^2w^2.
$$

The two terms share $e$. These separate extrema need not be simultaneous.
As a check, minimize $\max(0,|e|-b)^2+(K-e)^2v^2$ on $[l,r]$ by testing
endpoints, included breaks $\pm b$ and stationary points on each quadratic
piece. Maximize $(|e|+b)^2+(K-e)^2w^2$ at the endpoints by convexity.
This tighter calculation gives the same decisions in this table.

| Level | Places on $y$ | $b$ in $10^{-9}$ Ry | Pass | Unresolved | Fail |
|---|---:|---:|---:|---:|---:|
| Matched | 12 | 3 | 0 | 195 | 130 |
| Direct 9 | 12 | 3 | 0 | 169 | 156 |
| Matched | 13 | 3 | 15 | 105 | 205 |
| Matched | 14 | 3 | 15 | 75 | 235 |
| Matched | 12 | 0 | 0 | 195 | 130 |
| Direct 9 | 13 | 3 | 15 | 89 | 221 |
| Direct 9 | 14 | 3 | 25 | 43 | 257 |
| Matched | 14 | 0 | 20 | 60 | 245 |
| Direct 9 | 14 | 0 | 39 | 11 | 275 |
| Exact | Exact | 3 | 29 | 32 | 264 |
| Exact | Exact | 0 | 44 | 0 | 281 |

At twelve places every $y$ prints as zero. For $k=0$, even exact $E,h$
leave $K d_{12}=5\times10^{-8}$ Ry, five times the unsquared limit.
The direct level alone increases the number of failures established but
cannot certify a pass. With exact $E,y$, the operator allowance alone still
leaves 32 unresolved. The term $-e$ in $K-e$ matters: at $j=4$, $h=0$,
$k=3$ passes and $k=-3$ fails. Replacing $K-e$ by $K$ would put both on
the boundary.

## 2. Direct density: earlier vector, final samples or radial map?

Use numerical values in bohr for length, electrons per bohr for radial
density and electrons for weighted differences. Write $s=10^{-12}$ as a
numerical scale. Use two unit weights, two occupations of two, final s
samples $x=0.30,y=0.80$ in inverse square-root bohr and exact p samples
$(0,1)$. The dimensionless s contraction is the first sample times the
square root of one bohr. Its radial augmentation is $(3+\delta,0)$ in
inverse bohr. The p contribution has no augmentation. Compare

$$
\rho_f=(2(4+\delta)x^2,2y^2+2),\qquad
\rho_o=(0.72+ks/10,3.28-ks/10),\quad 0\le k\le200.
$$

Use hidden $\delta=0$ and integer $k$. Each total is four, but the exact
weighted absolute difference is $ks/5$. The verifier receives the two earlier
rows rounded separately to $n$ places, not their sum, and both final s
samples to $m$ places. The map allowance is $|\delta|\le ps$. This varies
one radial coefficient, not an integrated metric or a physical UPF.

Form $\widehat D$ from the displayed earlier rows and total final density
at the displayed centers with $\delta=0$. Use the [direct comparison](atomic-observation-comparison.md#direct-comparison)
with $T=20s$, $b_e=0$ and

$$
b_o=2d_n,\qquad b_f=8(0.60+d_m)d_m+2(1.60+d_m)d_m
                +2ps(0.30+d_m)^2.
$$

Here $d_{\rm exact}=0$. The shared $x$ enters both the sample square and
augmentation. The last term includes the product of map and sample errors.
Do not add an independent normalization error to these same observations.

| Earlier $n$ | Final $m$ | $p$ | Pass | Unresolved | Fail |
|---|---:|---:|---:|---:|---:|
| 12 | 12 | 10 | 66 | 69 | 66 |
| 13 | 12 | 10 | 71 | 59 | 71 |
| 12 | 13 | 10 | 86 | 29 | 86 |
| 12 | 12 | 0 | 75 | 51 | 75 |
| 13 | 13 | 10 | 89 | 23 | 89 |
| 13 | 14 | 10 | 91 | 19 | 91 |
| 13 | 13 | 0 | 98 | 5 | 98 |
| Exact | Exact | 10 | 92 | 18 | 91 |
| Exact | Exact | 0 | 101 | 0 | 100 |

Starting at $(12,12,10)$, improving the earlier display by one place
reduces the unresolved count by 10; improving the final samples instead
reduces it by 40. At $(13,13,10)$, removing map uncertainty reduces it by
18 versus four for another final place. In budget terms, the sample-only
error is $8d_m+10d_m^2$, versus $2ps(0.30+d_m)^2$ for the map including
its interaction with the sample. For $p=10$, the sample term drops from
just over $4s$ to just over $0.4s$ between 12 and 13 places, crossing the
map term near $1.8s$. The ranking is not a property of the writer alone.

For example, at $k=90$ and $n=13$ the remaining allowance for $b_f$ is
$1.9s$. With $p=10$, $m=13$ gives just over $2.2s$ and $m=14$ gives just
over $1.84s$: only the latter certifies a pass. At $k=95$, even exact
samples and exact earlier rows leave $1.8s$ of map uncertainty against a
margin of $s$. This budget cannot certify that pass by adding digits alone.

## 3. Screening: when precision cannot replace branch evidence

Use the same final samples and radial map, but a separate, deliberately
discontinuous scalar response. For density numbers $r=(r_1,r_2)$ in the
units above, define numerical values in Ry by

$$
W(r)=(r_1-0.72)-(r_2-3.28)+25s\,\mathbf 1_{r_1\ge0.72},\qquad
V_{\rm in}=25s-ks/5.
$$

The contrast converts density numbers to Ry at one Ry per unit of density.
This is **not PBE** or a statement about the size of any native switch.
For $k=0,\ldots,200$ the true final density is on the included side of the
switch. Compare $|W(\rho_f)-V_{\rm in}|=ks/5$ with $20s$ Ry. Here $n$
refers to the input potential, not an earlier density. No earlier density
error enters this comparison.

For each permitted jump $J$ in $\{0,25s\}$, center a signed interval at
$J-(V_{\rm in})_n$ with radius $b_f+d_n$ in these units. Take the range of
absolute values on each interval, then the smallest lower and largest upper
endpoint over branches. This is conservative: branch and contrast share the
first sample. “Known” means independent evidence restricts the jump to $25s$
or all inputs are exact. An earlier branch label is not such evidence.

| Input $n$ | Final $m$ | $p$ | Branch | Pass | Unresolved | Fail |
|---|---:|---:|---|---:|---:|---:|
| 12 | 12 | 10 | Both | 10 | 191 | 0 |
| 13 | 12 | 10 | Both | 16 | 185 | 0 |
| 12 | 13 | 10 | Both | 50 | 151 | 0 |
| 13 | 13 | 0 | Both | 70 | 131 | 0 |
| 13 | 14 | 0 | Both | 74 | 127 | 0 |
| 12 | 12 | 10 | Known | 68 | 65 | 68 |
| 13 | 13 | 0 | Known | 98 | 5 | 98 |
| Exact | Exact | 0 | Known | 101 | 0 | 100 |

At $k=150$ the true discrepancy is $30s$ Ry. Even with exact input and map,
every finite display of $x=0.30$ with at least one decimal place also allows
$x$ just below $0.30$, keeping $y=0.80$. That puts the discrepancy arbitrarily
close to $5s$ Ry. The same display therefore permits both decisions, not
just a loose interval estimate. A separate proof that $r_1\ge0.72$ would
exclude the second case; adding places to this symmetric cell would not.

## What to establish before asking for more precision

1. Keep [call identity and solver status](atomic-observation-requirements.md)
   separate from precision. A more precise record of the wrong call is useless.
2. For each proposed decision, identify the actual field transformations,
   signed inputs, operator sensitivities, branch conditions and non-observation
   errors. First test whether exact observations could meet the remaining
   budget. Then vary individual fields and combinations against that budget.
3. Distinguish a conservative bound that needs tightening from two compatible
   inputs giving opposite answers. Only the latter demonstrates an information
   gap under the stated assumptions. Neither establishes a native precision
   requirement without the corresponding silicon evidence.

No AE stability estimate, native screened operator, PBE response bound or
physical limit follows. [Qualification](atomic-qualification.md) remains open.
