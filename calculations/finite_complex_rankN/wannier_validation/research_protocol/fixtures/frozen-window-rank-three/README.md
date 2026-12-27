# Frozen-window rank-three fixture: exact Lean replay

**Evidence:** Local exact fixture replay, completed 2026-12-23. The numerical Stage 2 selector and its acceptance tests are unexecuted. The [LaTeX protocol](protocol.tex) defines the experiment; [fixture.json](fixture.json) is the exact authored data.

The replay computes the ambient score operator and its four-dimensional compression from the two supplied projectors and weights. In the gapped case, the intended feasible projector attains `21/8` and the opposite cutoff line loses `1/2`. At the tied cutoff the two feasible projectors are distinct, have squared Frobenius distance `2`, and both attain `9/4`. The checked exact eigenrelations and invertible eigenbasis give cutoff gaps `1/2` and `0`. The ambient operator sends part of `e1` into `e5` in both cases (coefficients `1/8` and `1/4`); the lifted compression has zero component there. The scalar trace bounds are checked under the admissible-projector-diagonal hypotheses stated in the protocol.

The generator verifies the exact fixture digest before rendering the rectangular window, matrix entries, weights, and oracle values. Two renders matched byte-for-byte. A scratch copy with an altered expected score was rejected before emitting Lean. The 11 named declarations in [replay-output.txt](replay-output.txt) checked successfully with warnings treated as errors and use only `propext`, `Classical.choice` and `Quot.sound`.

| Identity | Value |
| --- | --- |
| Formal commit | `cab1641f4295c5dfad03cbe69fbc662005311946` |
| Lean | `4.36.0`, `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`, arm64 macOS |
| `fixture.json` SHA-256 | `10925dfe6b58e9b1482bfc8463dffee5c46080fab89575a952aae86c12dd8852` |
| `render-replay.py` SHA-256 | `b093281d0514e13d0af99b72186bdea52ac708b62edfc258b00bf792bf46f9e3` |
| `Replay.lean.in` SHA-256 | `5d6e6e620fa654cfa67c26a8640abad5644ac2bc1f37acac9c894a3721c1bc00` |
| Generated `Replay.lean` SHA-256 | `3ac94553a94c8537e82fac540943d3c471a1dc19df04e1bc03f56547b6ed6571` |
| `replay-output.txt` SHA-256 | `ea7b0884efc54c2f39fe008620fc9e6fbced8816fc7472080d30e39465abc98b` |

To reproduce, use the pinned Formal checkout with its locked dependencies and the built `ProjectKoios.Numerics.Certificates.ComplexBinary64` import. From that checkout, render to a new scratch file and check it:

```sh
python3 /path/to/frozen-window-rank-three/render-replay.py /new/scratch/Replay.lean
lake env lean -j 1 -DwarningAsError=true /new/scratch/Replay.lean
```

The replay uses Formal's exact rational complex arithmetic, not a numerical eigensolver. Formal's generic one-step spillage theorem is cited in the protocol; this fixture replay checks the stated finite oracle values and scalar bounds, not a caller or floating-point acceptance bounds. The proposed numerical thresholds in `fixture.json` do not have a numerical result yet.
