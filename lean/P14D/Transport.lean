module

public import P14D.Cells

@[expose] public section

noncomputable section
namespace P14D
open Real Finset

/-! From centered test comparisons to transport upper bounds. The input
per-row inequalities are supplied by the circle argument in the paper. -/
variable {J : Type*} [Fintype J]

def mean (w v : J → ℝ) := (∑ j, w j * v j)/(∑ j, w j)

theorem aggregate {w v η : J → ℝ} {δ e : ℝ} {q : ℕ} (hq : 0 < q)
    (he : 0 ≤ e) (h : (q:ℝ)*e ≤ 1) (hw : ∀ j, 0 ≤ w j)
    (hw' : 1 ≤ ∑ j, w j) (hd : 0 ≤ δ) (ht : (∑ j, w j * η j) ≤ δ)
    (hg : ∀ j, 0 < w j → (q:ℝ)*v j ≤ ∑ i ∈ range q, centerCost q i (η j) e) :
    (q:ℝ)*mean w v ≤ (count q:ℝ)*δ + (if e=0 then 0 else 1/3) := by
  let b : ℝ := if e=0 then 0 else 1/3
  have hws := zero_lt_one.trans_le hw'
  rw [mean,←mul_div_assoc,div_le_iff₀ hws]
  have ha : (q:ℝ)*(∑ j, w j*v j) ≤ (count q:ℝ)*(∑ j, w j*η j)+b*(∑ j, w j) := by
    rw [mul_sum,mul_sum,mul_sum,←sum_add_distrib]
    refine sum_le_sum (fun j _ => ?_)
    rcases (hw j).eq_or_lt with hz|hp
    · simp [←hz]
    have hj : (q:ℝ)*v j ≤ (count q:ℝ)*η j+b :=
      (hg j hp).trans (center_cost hq _ _ he h)
    linarith only [mul_le_mul_of_nonneg_left hj hp.le]
  apply ha.trans
  rw [add_mul]
  exact add_le_add (mul_le_mul_of_nonneg_left
    (ht.trans (le_mul_of_one_le_right hd hw')) (Nat.cast_nonneg _)
    |>.trans (le_of_eq (mul_assoc _ _ _).symm)) le_rfl

theorem weight_budget {w η : J → ℝ} {δ A : ℝ} (hw : ∀ j, 0 ≤ w j)
    (hw' : 1 ≤ ∑ j, w j) (hA : 0 ≤ A) (hd : 0 ≤ δ)
    (hh : ∀ j, 0 < w j → w j * (η j+A) ≤ (A+δ)/Fintype.card J) :
    ∑ j, w j*η j ≤ δ := by
  have h : ∑ j, w j*(η j+A) ≤ ∑ _j : J, (A+δ)/(Fintype.card J : ℝ) := by
    apply sum_le_sum
    intro j _
    rcases (hw j).eq_or_lt with h|h
    · rw [←h,zero_mul]; positivity
    exact hh j h
  have hn : 0 < Fintype.card J := by
    by_contra! hh
    have := Fintype.card_eq_zero_iff.mp (Nat.eq_zero_of_le_zero hh)
    simp at hw'
    linarith
  simp only [mul_add,sum_add_distrib,←sum_mul,sum_const,card_univ,nsmul_eq_mul] at h
  rw [mul_div_cancel₀ _ (show (Fintype.card J:ℝ) ≠ 0 by positivity)] at h
  linarith [le_mul_of_one_le_left hA hw']

end P14D
