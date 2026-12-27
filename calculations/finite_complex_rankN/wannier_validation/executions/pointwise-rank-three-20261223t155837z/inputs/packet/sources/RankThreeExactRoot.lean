import ProjectKoios.Numerics.Certificates.SMVInitialization

/-! KSD synthetic rank-three fixture, version 1. The data and controls adapt
`tests/lean/SMVInitializationCertificate.lean` from Project Koios Formal at
`cab1641f4295c5dfad03cbe69fbc662005311946` (Apache-2.0). The checker and
soundness theorem remain owned by Formal. No numerical initializer is called. -/

open scoped ComplexOrder Matrix MatrixOrder Matrix.Norms.Frobenius
open Matrix

namespace KSD.WannierValidation.RankThreeExactRootV1

open ProjectKoios.Numerics.Certificates.ComplexBinary64
open ProjectKoios.Numerics.Certificates.SMVInitialization
open ProjectKoios.Papers.SouzaMarzariVanderbilt2001 (lowdinInitialFrame)

-- Each complex entry is a (real, imaginary) pair of logical binary64 words.
-- Shapes and order are fixed before decoding; arrays below are row-major.
private def zero : ℕ × ℕ := (0, 0)
private def one : ℕ × ℕ := (0x3ff0000000000000, 0)
private def two : ℕ × ℕ := (0x4000000000000000, 0)
private def negOne : ℕ × ℕ := (0xbff0000000000000, 0)
private def iWord : ℕ × ℕ := (0, 0x3ff0000000000000)
private def negI : ℕ × ℕ := (0, 0xbff0000000000000)
private def twoI : ℕ × ℕ := (0, 0x4000000000000000)
private def sixteenth : ℕ × ℕ := (0x3fb0000000000000, 0)

private def shaped {m n : ℕ} (pairs : Array (ℕ × ℕ)) (h : pairs.size = m * n) : Words m n :=
  (ofRowMajor m n pairs).get (by simp [ofRowMajor, h, Option.isSome])

-- Dimensionless entries in the ordered orthonormal ambient coordinates e₁,…,e₄.
-- B = [e₁, i e₂, e₄], U = diag(i, 1, -i), T₊ = B U R + e₃ [1, i, -1].
private def outer : Words 4 3 := shaped #[one, zero, zero, zero, iWord, zero,
  zero, zero, zero, zero, zero, one] (by decide)
private def trials : Words 4 3 := shaped #[twoI, negOne, zero, one, twoI, zero,
  one, iWord, negOne, zero, zero, negI] (by decide)
private def root : Words 3 3 := shaped #[two, iWord, zero, negI, two, zero,
  zero, zero, one] (by decide)
-- Independent literal expected frame B U, not a result returned by the checker.
private def expected : Words 4 3 := shaped #[iWord, zero, zero, zero, iWord, zero,
  zero, zero, zero, zero, zero, negI] (by decide)

-- Main squared frame-error budget zero; R - I = G†G for G = [1, i, 0].
private def exactCase : Certificate 4 3 3 1 where
  outerFrame := outer
  trials := trials
  candidate := expected
  root := root
  floorFactor := !![(1 : Exact), ⟨0, 1⟩, 0]
  floor := 1
  toleranceSq := 0

theorem exactReferenceAccepted : exactCase.check = true := by decide +kernel

theorem exactReferenceEqualsLowdinFrame :
    denote expected = lowdinInitialFrame (denote outer) (denote trials) := by
  have h := (Certificate.check_sound exactReferenceAccepted).2.2.2.2
  change ‖denote expected - lowdinInitialFrame (denote outer) (denote trials)‖ ^ 2 ≤
    ((0 : ℚ) : ℝ) at h
  simp only [Rat.cast_zero] at h
  have hz : ‖denote expected - lowdinInitialFrame (denote outer) (denote trials)‖ = 0 := by
    nlinarith [norm_nonneg (denote expected - lowdinInitialFrame (denote outer) (denote trials))]
  exact sub_eq_zero.mp (norm_eq_zero.mp hz)

-- Replace column three by the ambient vector e₃ while keeping the first two columns.
private def deficientTrials : Words 4 3 := shaped #[twoI, negOne, zero, one, twoI, zero,
  one, iWord, one, zero, zero, zero] (by decide)

theorem deficientTrialsHaveNonzeroAmbientMinor :
    ((decode deficientTrials).submatrix (Fin.castLE (by decide : 3 ≤ 4)) id).det =
      (⟨-3, 0⟩ : Exact) := by decide +kernel

theorem deficientProjectedGramHasNullVector :
    let A := (decode outer)ᴴ * decode deficientTrials
    (Aᴴ * A) *ᵥ ![0, 0, 1] = 0 := by decide +kernel

theorem projectedRankLossRejected :
    ({ exactCase with trials := deficientTrials }).check = false := by decide +kernel

private def signFlipped : Words 4 3 := shaped #[negI, zero, zero, zero, iWord, zero,
  zero, zero, zero, zero, zero, negI] (by decide)

theorem signFlipPreservesGramAndProjector : (decode signFlipped)ᴴ * decode signFlipped = 1 ∧
    decode signFlipped * (decode signFlipped)ᴴ = decode expected * (decode expected)ᴴ := by
  decide +kernel

theorem signFlipRejected :
    ({ exactCase with candidate := signFlipped }).check = false := by decide +kernel

-- Add e₃/16 to column one. The budget and the lower rejecting control are both fixed.
private def perturbed : Words 4 3 := shaped #[iWord, zero, zero, zero, iWord, zero,
  sixteenth, zero, zero, zero, zero, negI] (by decide)

theorem perturbationResidualSquared :
    let X := decode outer * ((decode outer)ᴴ * decode trials)
    residualPower (decode perturbed * decode root - X) = 5 / 256 := by decide +kernel

theorem perturbationAcceptedAtBoundary :
    ({ exactCase with candidate := perturbed, toleranceSq := 5 / 256 }).check = true := by
  decide +kernel

theorem perturbationRejectedBelowBoundary :
    ({ exactCase with candidate := perturbed, toleranceSq := 4 / 256 }).check = false := by
  decide +kernel

#print axioms exactReferenceAccepted
#print axioms exactReferenceEqualsLowdinFrame
#print axioms deficientTrialsHaveNonzeroAmbientMinor
#print axioms deficientProjectedGramHasNullVector
#print axioms projectedRankLossRejected
#print axioms signFlipPreservesGramAndProjector
#print axioms signFlipRejected
#print axioms perturbationResidualSquared
#print axioms perturbationAcceptedAtBoundary
#print axioms perturbationRejectedBelowBoundary

end KSD.WannierValidation.RankThreeExactRootV1
