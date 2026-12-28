module

public import P14D.Dirichlet
public import P14D.Transport

@[expose] public section

/-! Arithmetic upper bound for phase stability. Inputs are the
individual miss inequalities and the centered test comparisons
proved by integration in the paper. -/
noncomputable section
namespace P14D
open Real Finset

variable {J : Type*} [Fintype J]
variable {w v η : J → ℝ} {δ γ : ℝ}

def CenteredTests (w v η : J → ℝ) (γ : ℝ) :=
    ∀ a : ℚ, (a.den:ℝ)*error γ a ≤ 1 → ∀ j, 0 < w j →
      (a.den:ℝ)*v j ≤ ∑ i ∈ range a.den, centerCost a.den i (η j) (error γ a)

theorem sharp_upper (hg : 0 < γ) (hh : γ < 1/2) (hd : 0 < δ) (hd' : δ ≤ 1)
    (hw : ∀ j, 0 ≤ w j) (hw' : 1 ≤ ∑ j, w j)
    (hp : ∀ j, 0 < w j → w j * (η j+(1-γ)) ≤ (1-γ+δ)/Fintype.card J)
    (ht : CenteredTests w v η γ) : mean w v ≤ 7/12 * scale γ δ := by
  have hs := weight_budget hw hw' (by linarith : 0 ≤ 1-γ) hd.le hp
  obtain ⟨a,hδ,he,hq⟩ := pick hg hh hd hd'
  have hm := aggregate a.den_pos (error_nn γ a) he.le hw hw' hd.le hs (ht a he.le)
  have ha := denominator_pos a
  apply le_of_mul_le_mul_left _ ha
  have hc := mul_le_mul_of_nonneg_right (count_le a.den) hd.le
  have hu := mul_le_mul_of_nonneg_left hδ ha.le
  rcases hq with h|h
  · rw [h,ite_eq_left rfl] at hm
    nlinarith only [hm,hc,hu,mul_nonneg ha.le (hd.trans_le (first_test hg hh hd hd')).le]
  · have h₁ := (div_le_iff₀ ha).mp h
    have hr : (if error γ a=0 then (0:ℝ) else 1/3) ≤ 1/3 := by split <;> norm_num
    nlinarith only [hm,hc,hu,h₁,hr]

theorem exact_rational_upper (a : ℚ) (hd : 0 ≤ δ)
    (hw : ∀ j, 0 ≤ w j) (hw' : 1 ≤ ∑ j, w j)
    (hs : (∑ j, w j * η j) ≤ δ) (ht : CenteredTests w v η a) :
    mean w v ≤ (count a.den:ℝ)/a.den * δ := by
  have he : error a a=0 := by simp [error]
  have hz : (a.den:ℝ)*error a a ≤ 1 := by rw [he]; simp
  have hm := aggregate a.den_pos (error_nn a a) hz hw hw' hd hs (ht a hz)
  rw [he,ite_eq_left rfl,add_zero] at hm
  rw [div_mul_eq_mul_div,le_div_iff₀ (denominator_pos a),mul_comm]
  exact hm

end P14D
