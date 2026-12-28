module

public import P14D.Scale

@[expose] public section

noncomputable section
namespace P14D
open Real Finset

def error (γ : ℝ) (a : ℚ) := (a.den:ℝ)*|γ-(a:ℝ)|

theorem denominator_pos (a : ℚ) : (0:ℝ) < a.den := by exact_mod_cast a.den_pos

theorem error_eq (γ : ℝ) (a : ℚ) : error γ a = |(a.den:ℝ)*γ-a.num| := by
  rw [error,←show (a.den:ℝ)*(γ-(a:ℝ)) = a.den*γ-a.num from by
    rw [mul_sub,Rat.cast_def,mul_div_cancel₀ _ (denominator_pos a).ne'],abs_mul,abs_of_pos (denominator_pos a)]

theorem error_nn (γ : ℝ) (a : ℚ) : 0 ≤ error γ a := by
  rw [error_eq]
  exact abs_nonneg _

theorem dirichlet (γ T : ℝ) (hT : 1 ≤ T) :
    ∃ a : ℚ, (a.den:ℝ) ≤ T ∧ error γ a < 1/T := by
  have ht := zero_lt_one.trans_le hT
  obtain ⟨a,h,hden⟩ := Real.exists_rat_abs_sub_le_and_den_le γ
    ((Nat.one_le_floor_iff T).mpr hT)
  refine ⟨a,(Nat.cast_le.mpr hden).trans (Nat.floor_le ht.le),?_⟩
  calc
    _ ≤ 1/((⌊T⌋₊:ℝ)+1) := by
      rw [error,mul_comm,←le_div_iff₀ (denominator_pos a)]
      rw [← div_div] at h
      exact h
    _ < _ := one_div_lt_one_div_of_lt ht (Nat.lt_floor_add_one T)

theorem pick {γ δ : ℝ} (hg : 0 < γ) (hh : γ < 1/2) (hd : 0 < δ) (hd' : δ ≤ 1) :
    ∃ a : ℚ, (a.den:ℝ)*δ ≤ scale γ δ ∧
      (a.den:ℝ)*error γ a < 1 ∧
      (error γ a = 0 ∨ 1/(a.den:ℝ) ≤ scale γ δ) := by
  let D := scale γ δ
  have hb : δ ≤ D := first_test hg hh hd hd'
  have hd0 := hd.trans_le hb
  have ht : 1 ≤ D/δ := (one_le_div hd).mpr hb
  obtain ⟨a,hq,hr⟩ := dirichlet γ (D/δ) ht
  have ha := denominator_pos a
  have hqa := (le_div_iff₀ hd).mp hq
  have he := (error_nn γ a)
  have hs := (mul_lt_mul_of_pos_left hr ha).trans_le
    (show (a.den:ℝ)*(1/(D/δ)) ≤ 1 by
      rw [←mul_div_assoc,mul_one,div_le_iff₀ (zero_lt_one.trans_le ht),one_mul]
      exact hq)
  refine ⟨a,hqa,hs,?_⟩
  rcases he.eq_or_lt with e|e
  · exact Or.inl e.symm
  right
  have hr' : error γ a < 1 := hr.trans_le (div_le_self zero_le_one ht)
  have hres : 0 < residual γ a.den := by
    rw [error_eq] at e hr'
    exact residual_pos _ e hr'
  have hfirst : residual γ a.den < δ/D := by
    rw [one_div,inv_div] at hr
    rw [error_eq] at hr
    exact (nearest _ _).trans_lt hr
  have hδ : scale γ δ < δ / residual γ a.den :=
    (lt_div_iff₀ hres).mpr (by rw [mul_comm]; exact (lt_div_iff₀ hd0).mp hfirst)
  exact (min_le_iff.mp (scale_ge γ δ _ a.den_pos hres)).resolve_right (not_le.mpr hδ)

end P14D
