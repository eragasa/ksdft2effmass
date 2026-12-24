import ProjectKoios.Numerics.Certificates.FrozenSelection

open scoped Matrix Matrix.Norms.Frobenius
open Matrix
open ProjectKoios.Numerics.Certificates.ComplexBinary64
open ProjectKoios.Numerics.Certificates.FrozenSelection
namespace KSDSelectorConsumer

private def gapped : Certificate 5 4 3 2 6 0 where
  outerFrame := !![(4607182418800017408, 0), (0, 0), (0, 0), (0, 0);
    (0, 0), (4607182418800017408, 0), (0, 0), (0, 0);
    (0, 0), (0, 0), (4607182418800017408, 0), (0, 0);
    (0, 0), (0, 0), (0, 0), (4607182418800017408, 0);
    (0, 0), (0, 0), (0, 0), (0, 0)]
  neighbor := ![!![(4607182418800017408, 0), (0, 0), (0, 0), (0, 0), (0, 0);
    (0, 0), (4607182418800017408, 0), (0, 0), (0, 0), (0, 0);
    (0, 0), (0, 0), (4602678819172646912, 0), (0, 13826050856027422720), (0, 0);
    (0, 0), (0, 0), (0, 4602678819172646912), (4602678819172646912, 0), (0, 0);
    (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)],
    !![(4602678819172646912, 0), (0, 0), (0, 0), (0, 0), (4602678819172646912, 0);
    (0, 0), (4607182418800017408, 0), (0, 0), (0, 0), (0, 0);
    (0, 0), (0, 0), (4602678819172646912, 0), (0, 4602678819172646912), (0, 0);
    (0, 0), (0, 0), (0, 13826050856027422720), (4602678819172646912, 0), (0, 0);
    (4602678819172646912, 0), (0, 0), (0, 0), (0, 0), (4602678819172646912, 0)]]
  weight := ![(3 / 4), (1 / 4)]
  candidate := !![(0, 0), (4607182418800017408, 0), (0, 0);
    (4607182418800017408, 0), (0, 0), (0, 0);
    (0, 0), (0, 0), (13827916308072577996, 0);
    (0, 0), (0, 0), (0, 13827916308072577996)]
  projector := !![⟨1, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨1, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨0, 0⟩, ⟨(1 / 2), 0⟩, ⟨0, (-1 / 2)⟩;
    ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, (1 / 2)⟩, ⟨(1 / 2), 0⟩]
  leftInverse := !![⟨0, 0⟩, ⟨1, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨1, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨0, 0⟩, ⟨(-1125899906842624 / 1592262918131443), 0⟩, ⟨0, (1125899906842624 / 1592262918131443)⟩]
  upperFactor := !![⟨(3 / 4), 0⟩, ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨(1 / 4), 0⟩, ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨(1 / 2), 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨(1 / 2), 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨(1 / 2), 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨0, 0⟩, ⟨(1 / 2), 0⟩, ⟨0, (-1 / 2)⟩]
  lowerFactor := fun i => Fin.elim0 i
  shift := (1 / 4)
  gramToleranceSq := 1 / 2 ^ 72
  scoreTolerance := 1 / 2 ^ 36

 theorem gapped_accepted : gapped.check = true := by decide +kernel
 theorem gapped_sound : gapped.Sound := Certificate.check_sound gapped_accepted
#print axioms gapped_accepted
#print axioms gapped_sound

private def tied : Certificate 5 4 3 2 6 0 where
  outerFrame := !![(4607182418800017408, 0), (0, 0), (0, 0), (0, 0);
    (0, 0), (4607182418800017408, 0), (0, 0), (0, 0);
    (0, 0), (0, 0), (4607182418800017408, 0), (0, 0);
    (0, 0), (0, 0), (0, 0), (4607182418800017408, 0);
    (0, 0), (0, 0), (0, 0), (0, 0)]
  neighbor := ![!![(4607182418800017408, 0), (0, 0), (0, 0), (0, 0), (0, 0);
    (0, 0), (4607182418800017408, 0), (0, 0), (0, 0), (0, 0);
    (0, 0), (0, 0), (4602678819172646912, 0), (0, 13826050856027422720), (0, 0);
    (0, 0), (0, 0), (0, 4602678819172646912), (4602678819172646912, 0), (0, 0);
    (0, 0), (0, 0), (0, 0), (0, 0), (0, 0)],
    !![(4602678819172646912, 0), (0, 0), (0, 0), (0, 0), (4602678819172646912, 0);
    (0, 0), (4607182418800017408, 0), (0, 0), (0, 0), (0, 0);
    (0, 0), (0, 0), (4602678819172646912, 0), (0, 4602678819172646912), (0, 0);
    (0, 0), (0, 0), (0, 13826050856027422720), (4602678819172646912, 0), (0, 0);
    (4602678819172646912, 0), (0, 0), (0, 0), (0, 0), (4602678819172646912, 0)]]
  weight := ![(1 / 2), (1 / 2)]
  candidate := !![(0, 0), (4607182418800017408, 0), (0, 0);
    (4607182418800017408, 0), (0, 0), (0, 0);
    (0, 0), (0, 0), (4607182418800017408, 0);
    (0, 0), (0, 0), (0, 0)]
  projector := !![⟨1, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨1, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨0, 0⟩, ⟨1, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩]
  leftInverse := !![⟨0, 0⟩, ⟨1, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨1, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨0, 0⟩, ⟨1, 0⟩, ⟨0, 0⟩]
  upperFactor := !![⟨(1 / 2), 0⟩, ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨(1 / 2), 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨(1 / 2), 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩]
  lowerFactor := fun i => Fin.elim0 i
  shift := (1 / 2)
  gramToleranceSq := 1 / 2 ^ 72
  scoreTolerance := 1 / 2 ^ 36

 theorem tied_accepted : tied.check = true := by decide +kernel
 theorem tied_sound : tied.Sound := Certificate.check_sound tied_accepted
#print axioms tied_accepted
#print axioms tied_sound


theorem gapped_matches_authored_projector :
    gapped.projector = !![1, 0, 0, 0; 0, 1, 0, 0;
      0, 0, ⟨1 / 2, 0⟩, ⟨0, -(1 / 2)⟩; 0, 0, ⟨0, 1 / 2⟩, ⟨1 / 2, 0⟩] := by
  decide +kernel

theorem gapped_not_exact_raw_gram :
    (decode gapped.candidate)ᴴ * decode gapped.candidate ≠ 1 := by decide +kernel

theorem gapped_zero_gram_budget_rejected :
    ({ gapped with gramToleranceSq := 0 }).check = false := by decide +kernel

theorem forged_inverse_rejected :
    ({ gapped with leftInverse := 0 }).check = false := by decide +kernel

theorem invalid_candidate_rejected :
    ({ gapped with candidate := fun _ _ => (9218868437227405312, 0) }).check =
      false := by
  decide +kernel

private def tiedOther : Certificate 5 4 3 2 6 0 :=
  { tied with
    candidate := !![(4607182418800017408, 0), (0, 0), (0, 0); (0, 0), (4607182418800017408, 0), (0, 0); (0, 0), (0, 0), (0, 0); (0, 0), (0, 0), (4607182418800017408, 0)]
    projector := !![⟨1, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨1, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩, ⟨1, 0⟩]
    leftInverse := !![⟨1, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨1, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩;
    ⟨0, 0⟩, ⟨0, 0⟩, ⟨0, 0⟩, ⟨1, 0⟩] }

theorem tied_other_range_accepted : tiedOther.check = true := by decide +kernel
theorem tied_ranges_differ : tiedOther.projector ≠ tied.projector := by decide +kernel

-- Synthetic feasible but suboptimal range; not a substituted numerical return.
private def wrongGapped : Certificate 5 4 3 2 6 0 :=
  { gapped with
    candidate := tied.candidate
    projector := tied.projector
    leftInverse := tied.leftInverse }

theorem gapped_wrong_range_rejected : wrongGapped.check = false := by decide +kernel

#print axioms gapped_matches_authored_projector
#print axioms gapped_not_exact_raw_gram
#print axioms gapped_zero_gram_budget_rejected
#print axioms forged_inverse_rejected
#print axioms invalid_candidate_rejected
#print axioms tied_other_range_accepted
#print axioms tied_ranges_differ
#print axioms gapped_wrong_range_rejected


/-! KSD-specific acceptance: the fixed oracle values and three separate metrics.
No tied-case reference-projector comparison is made. These client bridges use
public embedding identities; they do not access checker-private declarations. -/

private lemma consumer_power_eq_norm_sq {u v : ℕ}
    (E : Matrix (Fin u) (Fin v) Exact) :
    (exactFrobeniusPower E : ℝ) = ‖E.map embed‖ ^ 2 := by
  rw [Matrix.frobenius_norm_def, ← Real.sqrt_eq_rpow, Real.sq_sqrt (by positivity)]
  simp only [exactFrobeniusPower, Rat.cast_sum, Rat.cast_add, Rat.cast_pow, Real.rpow_two,
    Matrix.map_apply, embed_apply, Complex.sq_norm, Complex.normSq_apply]
  simp only [pow_two]

private lemma consumer_trace_map {u : ℕ} (E : Matrix (Fin u) (Fin u) Exact) :
    (trace (E.map embed)).re = ((trace E).re : ℝ) := by
  have hs := map_sum (QuadraticAlgebra.reₗ (-1 : ℚ) 0) (fun i : Fin u => E i i) Finset.univ
  simp only [QuadraticAlgebra.reₗ_apply] at hs
  simp [Matrix.trace, embed_apply, hs]

private lemma consumer_norm_bound {u v : ℕ} (E : Matrix (Fin u) (Fin v) ℂ)
    (h : ‖E‖ ^ 2 ≤ (1 / 2 ^ 72 : ℝ)) : ‖E‖ ≤ (1 / 2 ^ 36 : ℝ) := by
  norm_num at h ⊢
  nlinarith [norm_nonneg E]

private lemma consumer_raw_score_bound {d m r k a b : ℕ}
    (c : Certificate d m r k a b) (h : c.Sound) (q : ℚ)
    (hL : (trace (c.projector * c.scoreMatrix)).re = q)
    (hU : c.shift * r + (trace (c.upperFactorᴴ * c.upperFactor)).re = q) :
    |(trace ((denote c.candidate)ᴴ * c.scoreMatrix.map embed * denote c.candidate)).re -
      (q : ℝ)| ≤ c.scoreTolerance := by
  have hl : (trace (c.projector.map embed * c.scoreMatrix.map embed)).re = (q : ℝ) := by
    rw [← Matrix.map_mul, consumer_trace_map, hL]
  have hu : (c.shift : ℝ) * r +
      (trace ((c.upperFactor.map embed)ᴴ * c.upperFactor.map embed)).re = (q : ℝ) := by
    rw [← map_adjoint, ← Matrix.map_mul, consumer_trace_map]
    exact_mod_cast hU
  exact h.raw_score_enclosure (q : ℝ) hl.le hu.ge

/-- KSD gapped Gram-norm acceptance, not an exact Gram identity. -/
theorem ksd_gapped_gram_norm :
    ‖(denote gapped.candidate)ᴴ * denote gapped.candidate - 1‖ ≤ (1 / 2 ^ 36 : ℝ) := by
  apply consumer_norm_bound
  convert gapped_sound.gram_defect_le using 1; norm_num [gapped]

/-- KSD tied Gram-norm acceptance; no chosen reference projector. -/
theorem ksd_tied_gram_norm :
    ‖(denote tied.candidate)ᴴ * denote tied.candidate - 1‖ ≤ (1 / 2 ^ 36 : ℝ) := by
  apply consumer_norm_bound
  convert tied_sound.gram_defect_le using 1; norm_num [tied]

/-- For this gapped input the range score and dual bound equal KSD's fixed oracle. -/
theorem ksd_gapped_oracle_enclosed :
    (trace (gapped.projector * gapped.scoreMatrix)).re = (21 / 8 : ℚ) ∧
    gapped.shift * 3 + (trace (gapped.upperFactorᴴ * gapped.upperFactor)).re =
      (21 / 8 : ℚ) := by decide +kernel

/-- At the tie the common optimal value is fixed, not the optimizer's range. -/
theorem ksd_tied_oracle_enclosed :
    (trace (tied.projector * tied.scoreMatrix)).re = (9 / 4 : ℚ) ∧
    tied.shift * 3 + (trace (tied.upperFactorᴴ * tied.upperFactor)).re =
      (9 / 4 : ℚ) := by decide +kernel

/-- KSD's separate two-sided raw trace-score acceptance. -/
theorem ksd_gapped_absolute_score :
    |(trace ((denote gapped.candidate)ᴴ * gapped.scoreMatrix.map embed *
      denote gapped.candidate)).re - (21 / 8 : ℝ)| ≤ (1 / 2 ^ 36 : ℝ) := by
  convert consumer_raw_score_bound gapped gapped_sound (21 / 8)
    ksd_gapped_oracle_enclosed.1 ksd_gapped_oracle_enclosed.2 using 1 <;> norm_num [gapped]

/-- KSD's tied raw trace-score acceptance, with no projector-oracle comparison. -/
theorem ksd_tied_absolute_score :
    |(trace ((denote tied.candidate)ᴴ * tied.scoreMatrix.map embed *
      denote tied.candidate)).re - (9 / 4 : ℝ)| ≤ (1 / 2 ^ 36 : ℝ) := by
  convert consumer_raw_score_bound tied tied_sound (9 / 4)
    ksd_tied_oracle_enclosed.1 ksd_tied_oracle_enclosed.2 using 1 <;> norm_num [tied]

-- KSD's own reference prescription: Q* = B† N_u B, coefficient coordinates.
private def ksdGappedReference : Matrix (Fin 4) (Fin 4) Exact :=
  (decode gapped.outerFrame)ᴴ * decode (gapped.neighbor 0) * decode gapped.outerFrame

/-- The raw rounded frame product, not auxiliary exact range P, meets the squared tolerance. -/
theorem ksd_gapped_raw_product_squared :
    exactFrobeniusPower (decode gapped.candidate * (decode gapped.candidate)ᴴ -
      ksdGappedReference) ≤ (1 / 2 ^ 72 : ℚ) := by decide +kernel

/-- The corresponding KSD Frobenius norm statement in complex coordinates. -/
theorem ksd_gapped_raw_product_norm :
    ‖denote gapped.candidate * (denote gapped.candidate)ᴴ -
      ksdGappedReference.map embed‖ ≤ (1 / 2 ^ 36 : ℝ) := by
  have hv : valid gapped.candidate = true := by decide +kernel
  have hc := map_decode_eq_denote hv
  have hh := Rat.cast_le (K := ℝ).2 ksd_gapped_raw_product_squared
  simp only [consumer_power_eq_norm_sq, Matrix.map_sub embed (map_sub embed),
    Matrix.map_mul, map_adjoint, hc, Rat.cast_div, Rat.cast_one, Rat.cast_pow,
    Rat.cast_ofNat] at hh
  exact consumer_norm_bound _ hh

#print axioms ksd_gapped_gram_norm
#print axioms ksd_tied_gram_norm
#print axioms ksd_gapped_oracle_enclosed
#print axioms ksd_tied_oracle_enclosed
#print axioms ksd_gapped_absolute_score
#print axioms ksd_tied_absolute_score
#print axioms ksd_gapped_raw_product_squared
#print axioms ksd_gapped_raw_product_norm

/-- The three exact gapped quantities agree with KSD's sealed rational report. -/
theorem ksd_gapped_recorded_metrics :
    exactFrobeniusPower ((decode gapped.candidate)ᴴ * decode gapped.candidate - 1) =
      (202063538470986548067739141009 /
        6427752177035961102167848369364650410088811975131171341205504 : ℚ) ∧
    (trace ((decode gapped.candidate)ᴴ * gapped.scoreMatrix * decode gapped.candidate)).re =
      (26620662604792816082886423867387 / 10141204801825835211973625643008 : ℚ) ∧
    exactFrobeniusPower (decode gapped.candidate * (decode gapped.candidate)ᴴ -
      ksdGappedReference) = (202063538470986548067739141009 /
        6427752177035961102167848369364650410088811975131171341205504 : ℚ) := by
  decide +kernel

/-- Tied recorded Gram and score values, deliberately excluding any reference comparison. -/
theorem ksd_tied_recorded_metrics :
    exactFrobeniusPower ((decode tied.candidate)ᴴ * decode tied.candidate - 1) = 0 ∧
    (trace ((decode tied.candidate)ᴴ * tied.scoreMatrix * decode tied.candidate)).re =
      (9 / 4 : ℚ) := by decide +kernel

#print axioms ksd_gapped_recorded_metrics
#print axioms ksd_tied_recorded_metrics

end KSDSelectorConsumer

