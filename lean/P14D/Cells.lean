module

public import P14D.Center

@[expose] public section

noncomputable section
namespace P14D
open Real Finset

def shift (q i : ℕ) (e : ℝ) := ((i:ℝ)-((q:ℝ)-1)/2)*e/q

theorem half_cell (q i : ℕ) (hi : i<q) (e : ℝ) (he : 0 ≤ e) (h : (q:ℝ)*e ≤ 1) :
    |shift q i e| ≤ 1/(2*q:ℝ) := by
  have hp : 0 < (q:ℝ) := Nat.cast_pos.mpr (Nat.zero_lt_of_lt hi)
  have ha : (i:ℝ)+1 ≤ q := by exact_mod_cast hi
  have iu : 0 ≤ (i:ℝ) := by positivity
  rw [shift,abs_div,abs_of_pos hp,abs_mul,abs_of_nonneg he,mul_comm (2:ℝ),←div_div,
    div_right_comm,div_le_div_iff_of_pos_right hp]
  have b : |(i:ℝ)-((q:ℝ)-1)/2| ≤ q/2 := abs_le.mpr ⟨by linarith,by linarith⟩
  exact (mul_le_mul_of_nonneg_right b he).trans (by linarith)

def cell (q i : ℕ) (e : ℝ) := 1/(4*q:ℝ)+(q:ℝ)*shift q i e^2

theorem cell_total {q : ℕ} (hq : 0 < q) (e : ℝ) :
    ∑ i ∈ range q, cell q i e = 1/4+((q:ℝ)^2-1)*e^2/12 := by
  have hp : 0 < (q:ℝ) := by exact_mod_cast hq
  have b (i : ℕ) : cell q i e = 1/(4*q:ℝ)+(((i:ℝ)-((q:ℝ)-1)/2)^2)*(e^2/q) := by
    unfold cell shift
    field_simp
  simp only [b,sum_add_distrib,sum_const,card_range,nsmul_eq_mul,←sum_mul,variance]
  field_simp

theorem cell_bound {q : ℕ} (hq : 0 < q) (e : ℝ) (he : 0 ≤ e) (h : (q:ℝ)*e ≤ 1) :
    ∑ i ∈ range q, cell q i e ≤ 1/3 := by
  rw [cell_total hq]
  have a : ((q:ℝ)*e)^2 ≤ 1^2 := pow_le_pow_left₀ (by positivity) h 2
  nlinarith only [a,sq_nonneg e]

def centerCost (q : ℕ) (i : ℕ) (δ e : ℝ) :=
    |(i:ℝ)-((q/2:ℕ):ℝ)| * δ + (if e=0 then 0 else cell q i e)

theorem center_cost {q : ℕ} (hq : 0 < q) (δ e : ℝ) (he : 0 ≤ e) (h : (q:ℝ)*e ≤ 1) :
    ∑ i ∈ range q, centerCost q i δ e ≤ (count q:ℝ)*δ+(if e=0 then 0 else 1/3) := by
  simp only [centerCost,sum_add_distrib,←sum_mul,centered]
  split
  · simp
  · exact add_le_add le_rfl (cell_bound hq e he h)

end P14D
