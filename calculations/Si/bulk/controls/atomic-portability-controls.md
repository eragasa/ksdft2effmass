# C1 V — synthetic checks before any native observation design

These are **invented cases**, not QE outputs, silicon precision estimates or
a provider test suite. They test distinct claims from the [source assessment](atomic-portability.md)
and [observation requirements](atomic-observation-requirements.md). Check
that each required read has a definition before doing arithmetic. Establish
which events supplied the operands before comparing them. A narrow error
interval cannot repair either missing evidence.

## Check coverage without assigning the missing values

Treat an undefined entry as an absent definition, **not** a number, NaN or
an observed zero. Compare the required index set with the set defined on
every relevant path. The following masks describe hypothetical coverage,
not possible bit patterns of uninitialized memory.

- For the AE order `1S 2S 2P 3S 3P`, always mark the valence comparison
  fields defined. Enumerate all eight masks on the first three fields.
  With $s,p$ defined states of each angular momentum, the number of intended
  same-$l$ upper-triangle pairs with both fields defined is
  $s(s+1)/2+p(p+1)/2$. Counts `2,4,6,7,9` occur `1,3,2,1,1` times.
  Only the full mask covers all nine comparisons. This tests operand
  coverage, not the equality itself. For the proposed scalar sentinel also
  require the expected pair set and valence map `(4,5)`; never report a
  core solver partner. A defined five-slot prefix plus one undefined tail
  still fails a six-slot copy. A pre-configuration copy with no defined
  source slots also fails. Skipping unused copies removes those reads;
  skipping only a later restore does not.
- Take three projector labels $(0,0,1)$. At each active row five ordered
  monopoles are assigned by the equal-label block. Enumerate all 16 subsets
  of the four remaining ordered positions $(1,3),(2,3),(3,1),(3,2)$.
  Only one subset covers an all-pair expression, even if the contraction
  for projector 3 is zero in an s state. Filling just one triangle fails.
  For three and six projectors, assign the packed one-based index
  $j(j-1)/2+i$ for $i\le j$ as a distinct synthetic **equal-label**
  monopole and zero otherwise. Check both orientations of every expanded
  entry. For $(0,0,1,1,2,2)$ the required counts are 12 preserved and 24
  defined zeros per row. This index check says nothing about actual values.

## Check the samples, not only an integrated result

Use the Simulations two-bin example with unit bohr weights. Two channels
have occupations two each and plain squared radial samples $(1/2,1/4)$
and $(1/4,3/4)$ per bohr. The p channel has zero augmentation. For the s
channel use dimensionless contractions $b=(1/2,1/4)^T$ and radial blocks
in inverse bohr

$$
Q_1=\begin{pmatrix}1/2&1/4\\1/4&1/2\end{pmatrix},\qquad
Q_2=\begin{pmatrix}1/4&-1/4\\-1/4&1/2\end{pmatrix}.
$$

The integrated matrix is $q=\mathrm{diag}(3/4,1)$. Add $2b^TQ_i b$ to the
occupation-weighted plain total at row $i$. The cross terms cancel on
integration, not row by row. For the three-projector version explicitly
define all unlike-label entries as zero and the p block as zero before
evaluating the ordered sum. Do not compute a density for an incomplete mask.

| Construction | $16\rho$ (electrons per bohr) | Weighted absolute difference from correct (electrons) |
|---|---:|---:|
| Both orders | `(31,33)` | 0 |
| No augmentation | `(24,32)` | $1/2$ |
| Drop one cross order | `(30,34)` | $1/8$ |
| Use the numbers in $q$ at each row, ignoring units | `(32,40)` | $1/2$ |
| Reverse the correct rows | `(33,31)` | $1/4$ |

Net charge misses the lost cross order and reversal. The absolute difference
alone cannot distinguish omission from substitution. Check keys, units and
ordered samples against independent expectations even when scalar checks agree.

## Select events on the branch actually taken

Suppose neither loop converged before iteration 199. Use mean squared
potential differences `L,E,H` equal to $0.999,1,1.001$ times an invented
`tr2` of $10^{-14}$ Ry². All can display `1.0E-14` at two significant
digits. Only `L` passes strict `<` ([writer audit](atomic-output-audit.md)).
For each loop the possible suffixes are `L`, `EL`, `HL`, `EE`, `EH`, `HE`,
`HH`. The first three converge at 199, 200, 200 respectively. The others
exhaust the loop, even if a later all-state PS call exists. Of 49 paired
suffixes, nine qualify for association; 40 do not. These independent loop
indices need not match.

For each of the nine use one attempt, configuration and grid. Require five
AE returns from its selected pass (ordinal $i$ to radial column $6-i$), the
occupied PS handoff from its own selected pass, that pass's later convergence
decision, then two final PS returns (ordinals and columns 1, 2). Columns
exclude radius. Hold other prerequisites fixed. Reject each of these 15
single changes to the **association**, without inferring a solver failure:

- Delete or duplicate final `3P`; replace it with occupied-call `3P` at the
  same iteration, a retry's final `3P`, or the right state bound to column 1.
- Replace the vector with a retry's, initialization's or the previous
  iteration's; reverse the row keys or change the grid identity.
- Permute handoff, PS decision and final call in any of the five other orders.

All 135 altered associations fail. Independently give each of the seven
selected codes the alternatives zero, one or missing. Of $3^7$ cases,
$3^7-2^7=2059$ have a known failure, $2^7-1=127$ lack evidence without a
known failure, and one has seven zeros. Keep any known failure even in an
incomplete record. With six other zeros, switching the last displayed level
from unchanged to changed cannot turn `3P` failure into success or a missing
code into a return. This is a rule for the selected codes, not a waiver of
warnings or the earlier occupied-call check.

## Separate the two precision budgets

Take the correct two-bin vector as the **estimated** earlier density. Add
$(k,-k)h$ for the estimated final density, $k=0,\ldots,10$ and
$h=10^{-10}$ electrons per bohr. Let $u=h\,(1\,\mathrm{bohr})$ and use
an illustrative limit $T=10u$. With independent per-row absolute error
allowances $oh,fh$ on earlier and final estimates, exact rational comparison
gives $\widehat D=2ku$ and $b=2(o+f)u$. Pass if $\widehat D+b\le T$,
fail if $\widehat D-b>T$, otherwise leave unresolved.

| $o$ | $f$ | Pass | Unresolved | Fail |
|---:|---:|---:|---:|---:|
| 0 | 0 | 6 | 0 | 5 |
| 0 | 1/2 | 5 | 1 | 5 |
| 1/2 | 1/2 | 5 | 2 | 4 |
| 1 | 1/2 | 4 | 3 | 4 |
| 0 | 6 | 0 | 11 | 0 |

At $o=f=1/2$, $k=4$ passes at upper equality; $k=6$ is unresolved at
lower equality. For each row of the table and each $k$, perturb the four
samples independently by minus their allowance, zero or plus their allowance.
All $5\cdot11\cdot3^4=4455$ checks lie in
$[\max(0,\widehat D-b),\widehat D+b]$, counting repeats at zero width.
The triangle inequality covers the continuous intervals. In the last row
an exact earlier vector cannot establish a pass even at zero estimated
change. Actual final error must include column rounding, projector integration,
map and arithmetic uncertainty; it cannot be read from the number of printed
digits. No physical tolerance or acceptance decision is proposed.
