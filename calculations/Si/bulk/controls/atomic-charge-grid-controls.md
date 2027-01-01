# C1 V — synthetic charge and grid controls

These are invented arithmetic and access records for the [charge and grid
assessment](atomic-charge-grid.md), not QE runs, UPF samples or a regression
report on a patch. Each check has a different observable: first access,
charge agreement, file identity, index coverage or numerical result. Keep
all failures even when another check cannot be completed.

## First access and imported charge

Use $Z=14$, all-electron occupations `(2,2,6,2,2)` and pseudo occupations
`(2,2)`. The occupation result is four. Changing just the last pseudo
occupation to three gives five; increasing the last all-electron occupation
by one as well gives four again. Both changes violate [V](atomic-reference.md).

At the pre-import decision, vary the incoming field independently of the
occupations. An absent definition is a missing write, **not** a numeric
sentinel. Stop that trace at the first uncovered read. The other three
values are deliberately defined controls, not mode-2 input options.

| Incoming `zval` | Read before assignment, as in the stock comparison | Proposed mode-2 first access |
|---|---|---|
| No definition | Uncovered read; no branch prediction | Write 4 |
| 0 | Read zero, assign 4 | Write 4 |
| 4 | Read matching 4, keep it | Write 4 |
| 5 | Read 5, mismatch | Write 4 |

An unconditional overwrite in **every** mode is a bad correction: in a
separate mode-3 branch control, supplied 5 versus calculated 4 must still
reach the mismatch check. A mode-3 zero default with noninteger calculated
$9/2$ must still encounter the noninteger check. These are isolated branch
contrasts, not proposed generator inputs.

Now use the proposed mode-2 write in all four cases. Keep a separate copy
of the expected four. Cross each case with:

- evidence of the opened file's identity: expected, different, or missing;
- the independently decoded header charge: $4$, $4+1/256$, $5$, or missing;
- the actual imported charge record: the same four alternatives independently.

These are fault injections into evidence, not a claim that one fixed file
can have multiple true headers. Assume exact numbers when present. The first
two numeric alternatives both display `4.00` at two decimals with nearest
rounding. Header and imported values both equal to five would agree with
each other but contradict the occupations. Matching fours do not identify
the opened file. A missing record never supplies a default.

Among $4\cdot3\cdot4^2=192$ cases, **160 conflict**, **28 are incomplete
without conflict**, and **4 are consistent** for these checks. To reproduce:
exclude known wrong identities and all known charges other than four, leaving
$4\cdot2^3=32$ cases. Only one per incoming field has all three records
present. Report a known conflict even if another record is missing. These
counts apply only to the proposed first write; later evidence cannot cure
an earlier uncovered read.

## Index coverage before arithmetic

Use capacity $N=8$ and $m=5,7,8$ active rows. These are index examples, not
permitted meshes. Track the two reads (total and ionic) and the total write
separately at subtraction. For each role choose a prefix ending at a distinct
member of $\{m-1,m,N\}$, allowing different roles to choose the same end.
These are access records, not Fortran expressions with mismatched shapes.
Require all three sets to be exactly $1:m$, including the last active row.

| $m$ | Records | Exact | Missing or extra accesses |
|---:|---:|---:|---:|
| 5 | 27 | 1 | 26 |
| 7 | 27 | 1 | 26 |
| 8 | 8 | 1 | 7 |

For each padded case independently mark each operand's entire tail defined
or undefined. Only one of four masks covers both full-width reads; all four
cover the active reads. Even fully defined tails do not permit extra accesses
under the proposed rule. Do not evaluate a missing value. Separately, of the
endpoint candidates $0,m,m+1$ only $m$ lies in $1:m$; $m+1$ can be within
capacity but outside the grid. This checks index bounds, not quadrature.

## Why active values can agree despite the wrong extent

For this contrast only, define **all** padding explicitly. On active rows
$i=1,\ldots,m$ set the ionic and initial total potentials to $L_i=-2i$ and
$V_i=i+1$ Ry. Each pass subtracts $L$, applies a prescribed increment to
the active screening values, then restores $L$ only on active rows. The
three increments in Ry are $i/2,-1/4,0$. These are test data, not a model
of the QE mixer. Exact cancellation gives the independent expected totals
$3i/2+1,3i/2+3/4,3i/2+3/4$ after successive restorations.

Use these independent choices:

- The three active lengths above and subtraction width $m$ or $N$ (two
  policies even when their widths coincide).
- Initial total tail $u=0$ or $11$ Ry and ionic tail $v=0$ or $-3$ Ry,
  constant per array. Count the settings even when there is no tail.
- A third-pass return before the limit with convergence, at the limit with
  convergence, or at the limit with equality to the threshold. For example,
  use positive threshold, residual-to-threshold ratio zero for convergence
  and one for equality, with limits 4, 3, 3 respectively. Neither of the
  first two passes terminates. The last case is exhaustion, not convergence;
  restoration still occurs. These are branch labels, not computed residuals.

All **72** traces give identical active results at fixed $m$ and pass number;
48 end with convergence and 24 with exhaustion. Of the 72, **24** have extra
accesses: the full-width policy at either padded length. Each such trace
has $6(N-m)$ excess reads and $3(N-m)$ excess writes across the three
subtractions. Its total tail is $u-jv$ after pass $j$, instead of $u$.
Half of those 24 traces leave even the tail values unchanged because $v=0$.
Thus checking final values alone misses 12 of the 24 extent violations even
with the padding included. The read and write sets distinguish all of them.
No conclusion about the contents of uninitialized storage follows.
