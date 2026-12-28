module

public import P14D.Scale

@[expose] public section

noncomputable section
namespace P14D
open Real Finset

/-! Centered cell comparison for q consecutive rotations. -/

theorem index_sum (q : ℕ) : (∑ i ∈ range q, (i:ℝ)) = q*(q-1:ℝ)/2 := by
  induction q with
  | zero => simp
  | succ q ih => rw [sum_range_succ,ih,Nat.cast_succ]; ring

theorem square_sum (q : ℕ) :
    (∑ i ∈ range q, (i:ℝ)^2) = q*(q-1:ℝ)*(2*q-1)/6 := by
  induction q with
  | zero => simp
  | succ q ih => rw [sum_range_succ,ih,Nat.cast_succ]; ring

theorem variance (q : ℕ) :
    (∑ i ∈ range q, ((i:ℝ)-((q:ℝ)-1)/2)^2) = (q:ℝ)*(q^2-1)/12 := by
  simp only [sub_sq,sum_add_distrib,sum_sub_distrib,←sum_mul,←mul_sum,
    index_sum,square_sum,sum_const,card_range,nsmul_eq_mul]
  ring

theorem offset_sum (k n : ℕ) :
    (∑ i ∈ range (k+n), |(i:ℝ)-k|) = k*(k+1:ℝ)/2+n*(n-1:ℝ)/2 := by
  rw [sum_range_add]
  have h₁ : ∑ i ∈ range k, |(i:ℝ)-k| = ∑ i ∈ range k, ((k:ℝ)-i) := by
    apply sum_congr rfl
    intro i hi
    have : (i:ℝ)<k := Nat.cast_lt.mpr (mem_range.mp hi)
    rw [abs_of_neg (by linarith : (i:ℝ)-k<0),neg_sub]
  have h₂ : ∑ i ∈ range n, |((k+i:ℕ):ℝ)-k| = ∑ i ∈ range n, (i:ℝ) := by
    apply sum_congr rfl
    intro i _
    rw [Nat.cast_add,add_sub_cancel_left,abs_of_nonneg (Nat.cast_nonneg _)]
  rw [h₁,h₂,sum_sub_distrib,sum_const,card_range,nsmul_eq_mul,index_sum,index_sum]
  ring

def count (q : ℕ) := (q / 2 : ℕ)*(q-q/2)

theorem centered (q : ℕ) :
    (∑ i ∈ range q, |(i:ℝ)-((q/2 : ℕ):ℝ)|) = (count q:ℝ) := by
  let k := q/2
  let n := q-k
  have e : k+n=q := by unfold n k; omega
  have ht := offset_sum k n
  rw [e] at ht
  unfold count
  rw [Nat.cast_mul]
  change _ = (k:ℝ)*(n:ℝ)
  rw [ht]
  have hc : n=k ∨ n=k+1 := by unfold n k; omega
  rcases hc with he|he <;> rw [he] <;> push_cast <;> ring

theorem count_le (q : ℕ) : (count q:ℝ) ≤ (q:ℝ)^2/4 := by
  unfold count
  rw [Nat.cast_mul,Nat.cast_sub (by omega)]
  nlinarith [sq_nonneg ((q:ℝ)-2*((q/2:ℕ):ℝ))]

end P14D
