module

public import Mathlib.NumberTheory.DiophantineApproximation.Basic
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.NormNum
public import Mathlib.Tactic.GCongr

@[expose] public section

noncomputable section
namespace P14D
open Real Finset

/-! The exact arithmetic modulus in the phase stability theorem. -/
def residual (γ : ℝ) (q : ℕ) : ℝ := |q*γ-(round (q*γ) : ℝ)|

def tests (γ δ : ℝ) : Set ℝ :=
  {v | ∃ q : ℕ, 0 < q ∧ 0 < residual γ q ∧ v = min (1 / (q:ℝ)) (δ / residual γ q)}

def scale (γ δ : ℝ) := sSup (tests γ δ)

theorem scale_ge (γ δ : ℝ) (q : ℕ) (hq : 0 < q) (hr : 0 < residual γ q) :
    min (1 / (q:ℝ)) (δ / residual γ q) ≤ scale γ δ := by
  have hb : BddAbove (tests γ δ) := by
    refine ⟨1,?_⟩
    rintro v ⟨n,hn,_,rfl⟩
    have a : (1:ℝ) ≤ n := Nat.one_le_cast.mpr hn
    exact (min_le_left _ _).trans (div_le_self zero_le_one a)
  exact le_csSup hb ⟨q,hq,hr,rfl⟩

theorem first_test {γ δ : ℝ} (hg : 0 < γ) (hh : γ < 1/2) (hd : 0 < δ) (hd' : δ ≤ 1) :
    δ ≤ scale γ δ := by
  have e : residual γ 1=γ := by
    have hz : round γ=0 := round_eq_zero_iff.mpr ⟨by linarith,hh⟩
    simp [residual,hz,abs_of_pos hg]
  have h := scale_ge γ δ 1 (by decide) (e.symm ▸ hg)
  rw [e,Nat.cast_one,div_one] at h
  exact (le_min hd' (by rw [le_div_iff₀ hg]; nlinarith)).trans h

theorem nearest (x : ℝ) (z : ℤ) :
    |x-(round x : ℝ)| ≤ |x-z| := by
  by_cases h : |x-z| < 1/2
  · obtain ⟨a,b⟩ := abs_lt.mp h
    have hh : round x = z := round_eq_iff.mpr ⟨by linarith,by linarith⟩
    rw [hh]
  · exact (abs_sub_round x).trans (le_of_not_gt h)

theorem residual_pos {γ : ℝ} {q : ℕ} (z : ℤ) (h : 0 < |q*γ-z|) (h' : |q*γ-z| < 1) :
    0 < residual γ q := by
  by_contra! e
  rw [residual,abs_nonpos_iff,sub_eq_zero] at e
  let x := round (q * γ)
  have he : (q:ℝ)*γ = x := e
  rw [he] at h h'
  have e₁ : (0:ℤ) < |x-z| := by exact_mod_cast h
  have e₂ : |x-z| < (1:ℤ) := by exact_mod_cast h'
  omega

end P14D
