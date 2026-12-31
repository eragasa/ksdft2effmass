# Rank-three Wannier method controls

The [research protocol](research_protocol/index.md) separates two synthetic tests
of finite-rank operations. Each uses its own inputs. The second test does not
continue the first on a periodic mesh.

## Projected-trial initialization

The [exact-root fixture](research_protocol/fixtures/rank-three-exact-root-v1/README.md)
uses three trial directions in four ambient dimensions. Its Lean replay checks
synthetic inputs and expected outcomes, not a numerical call.

In the [pointwise execution](executions/pointwise-rank-three-20261223t155837z/README.md),
the initializer returned a frame for the full-rank case. Lean checked the saved
frame against the prescribed error budget. For the rank-deficient case, the
initializer reported projected rank loss and returned no frame. The capture
record documents that decision separately from the exact rejection check.

## Frozen outer-window selection

The [selector execution](executions/frozen-window-20261223t190322z/README.md)
retained three directions from a four-dimensional window in five ambient
dimensions. Both saved frames met the fixture tolerances. Only the gapped case
had a unique reference projector; the tied case had no such comparison.
The [Formal citation addendum](executions/frozen-window-20261223t190322z-formal-caac171e/README.md)
identifies the same Lean sources at a corrected revision. It records no new run.

The [paper draft](../../../docs/publications/papers/rankN_wannier_validation/manuscript.md)
relates the checks to the finite-dimensional results. Neither test establishes
convergence of coupled updates, agreement with Wannier90, or material validity.
