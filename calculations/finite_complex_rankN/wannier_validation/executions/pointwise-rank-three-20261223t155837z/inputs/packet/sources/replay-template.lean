import ProjectKoios.Numerics.Certificates.SMVInitialization

open scoped Matrix Matrix.Norms.Frobenius
open Matrix

namespace KSD.WannierValidation.CallerReplay

-- Literal byte arrays and their kernel decisions need more depth than the default.
set_option maxRecDepth 8192
set_option maxHeartbeats 2000000

open ProjectKoios.Numerics.Certificates.ComplexBinary64
open ProjectKoios.Numerics.Certificates.SMVInitialization
open ProjectKoios.Papers.SouzaMarzariVanderbilt2001 (lowdinInitialFrame)

-- Packed-word reader adapted from Formal tests/lean/SMVInitializationCallReplay.lean
-- at cab1641f4295c5dfad03cbe69fbc662005311946 (Apache-2.0).
private def packedWord {m n : ℕ} (data : ByteArray) (extent : data.size = 16 * (m * n))
    (i : Fin m) (j : Fin n) (component : Fin 2) : ℕ :=
  ∑ p : Fin 8, (data[16 * (i.val * n + j.val) + 8 * component.val + p.val]'(by
    have hIndex : i.val * n + j.val < m * n := calc
      _ < i.val * n + n := Nat.add_lt_add_left j.isLt _
      _ = (i.val + 1) * n := by rw [Nat.add_mul, Nat.one_mul]
      _ ≤ m * n := Nat.mul_le_mul_right n i.isLt
    have hc := component.isLt
    have hp := p.isLt
    rw [extent]
    omega)).toNat * 256 ^ p.val

private def packed (m n : ℕ) (bytes : ByteArray) (extent : bytes.size = 16 * (m * n)) : Words m n :=
  fun i j => (packedWord bytes extent i j 0, packedWord bytes extent i j 1)

private def outerBytes : ByteArray := ⟨#[@OUTER@]⟩
private def trialsBytes : ByteArray := ⟨#[@TRIALS@]⟩
private def deficientBytes : ByteArray := ⟨#[@DEFICIENT@]⟩
private def returnBytes : ByteArray := ⟨#[@RETURN@]⟩
private def exactRootBytes : ByteArray := ⟨#[@ROOT@]⟩
private def signFlipBytes : ByteArray := ⟨#[@FLIP@]⟩

private def certificate : Certificate 4 3 3 1 where
  outerFrame := packed 4 3 outerBytes (by decide)
  trials := packed 4 3 trialsBytes (by decide)
  candidate := packed 4 3 returnBytes (by decide)
  root := packed 3 3 exactRootBytes (by decide)
  floorFactor := !![(1 : Exact), ⟨0, 1⟩, 0]
  floor := 1
  toleranceSq := 1 / 2 ^ 80

theorem payloadAccepted : certificate.check = true := by decide +kernel

theorem payloadFrameErrorBound :
    ‖denote (packed 4 3 returnBytes (by decide)) -
      lowdinInitialFrame (denote certificate.outerFrame) (denote certificate.trials)‖ ^ 2 ≤
    ((1 / 2 ^ 80 : ℚ) : ℝ) :=
  (Certificate.check_sound payloadAccepted).2.2.2.2

-- This checks a frozen negative oracle, not a numerical rank decision.
theorem deficientInputIsRejectedByExactGate :
    ({ certificate with trials := packed 4 3 deficientBytes (by decide) }).check = false := by
  decide +kernel

theorem signFlippedOracleIsRejected :
    ({ certificate with candidate := packed 4 3 signFlipBytes (by decide) }).check = false := by
  decide +kernel

#print axioms payloadAccepted
#print axioms payloadFrameErrorBound
#print axioms deficientInputIsRejectedByExactGate
#print axioms signFlippedOracleIsRejected

end KSD.WannierValidation.CallerReplay
