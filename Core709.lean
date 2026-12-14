import Mathlib

/-! Selected lemmas for Absolute709.tex. The Fourier and matching arguments
are not formalized. No theorem here assumes that the #709 conclusion holds. -/

open MeasureTheory Finset
namespace Core709

/-- Dyadic scales starting from a, truncated at b. -/
noncomputable def cut (a b : ℝ) (j : ℕ) : ℝ :=
  if a * (1/2:ℝ)^j ≤ b then a * (1/2:ℝ)^j else 0

theorem cut_bound (n : ℕ) (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (∑ j ∈ range n, cut a b j) ≤ 2*a ∧ (∑ j ∈ range n, cut a b j) ≤ 2*b := by
  induction n generalizing a with
  | zero => simp only [range_zero, sum_empty]; constructor <;> positivity
  | succ n ih =>
    have sub : ∀ j, cut a b (j+1) = cut (a/2) b j := by
      intro j
      unfold cut
      rw [pow_succ, show a * ((1/2:ℝ)^j * (1/2)) = a/2 * (1/2:ℝ)^j by ring]
    rw [sum_range_succ', sum_congr rfl (fun j _ => sub j)]
    obtain ⟨h₁,h₂⟩ := ih (a/2) (by positivity)
    simp only [cut, pow_zero, mul_one] at *
    split_ifs with h <;> constructor <;> linarith

/-- Summation of the truncated tails on any measure space. In the paper
f is the modulus of the exponential sum and s is its squared L2 norm. -/
theorem level_sum {α : Type*} [MeasurableSpace α] (μ : Measure α)
    (n : ℕ) (f : α → ℝ) (s : ℝ) (hs : 0 < s)
    (hf : ∀ x, 0 ≤ f x) (h₂ : Integrable (fun x => (f x)^2) μ)
    (hi : ∀ j : ℕ, Integrable (fun x => cut 1 (8*f x/s) j * f x) μ)
    (hP : ∫ x, (f x)^2 ∂μ = s) :
    (∑ j ∈ range n, ∫ x, cut 1 (8*f x/s) j * f x ∂μ) ≤ 16 := by
  rw [← integral_finsetSum _ (fun j _ => hi j)]
  calc
    _ ≤ ∫ x, (16/s) * (f x)^2 ∂μ := by
      apply integral_mono (integrable_finsetSum _ (fun j _ => hi j)) (h₂.const_mul _)
      intro x
      simp only [← sum_mul]
      have hx := hf x
      have hc := (cut_bound n 1 (8*f x/s) (by norm_num) (by positivity)).2
      exact (mul_le_mul_of_nonneg_right hc hx).trans_eq (by ring)
    _ = 16 := by rw [integral_const_mul, hP, div_mul_cancel₀ _ hs.ne']

/-- Squared scalar inequality from the valuation split. -/
theorem sign_pair (x y : ℝ) :
    ((|x+y|^3 + |x-y|^3)/2)^2 ≤ (x^2+2*y^2)^3 := by
  rw [show ((|x+y|^3 + |x-y|^3)/2)^2 =
    ((x+y)^6 + (x-y)^6 + 2*|x^2-y^2|^3)/4 by
      rw [show x^2-y^2 = (x+y)*(x-y) by ring, abs_mul]
      have aux (z : ℝ) : |z|^6 = z^6 := by rw [← abs_pow, abs_of_nonneg (by positivity)]
      linear_combination aux (x+y) / 4 + aux (x-y) / 4]
  rcases le_total (y^2) (x^2) with h|h
  · rw [abs_of_nonneg (sub_nonneg.mpr h)]
    ring_nf
    nlinarith [show 0 ≤ x^2*y^4 by positivity, show 0 ≤ y^6 by positivity]
  · rw [abs_of_nonpos (sub_nonpos.mpr h)]
    have hx : 0 ≤ x^2*y^2*(y^2-x^2) := by
      exact mul_nonneg (by positivity) (sub_nonneg.mpr h)
    nlinarith [show 0 ≤ x^6 by positivity, show 0 ≤ y^6 by positivity,
      show 0 ≤ x^2*y^4 by positivity]

/-- Numerical absorption from (9), (10) and the squared residue bound. -/
theorem absorption (s L Z : ℝ) (hs : 0 < s) (hz : 0 ≤ Z)
    (lower : s*L^3 ≤ 28*Z^2)
    (upper : Z^2 ≤ s^2 + 18*16001*s*Z) : L^3 < 13999^3*s := by
  have hc : Z ≤ 288019*s := by
    by_contra! h
    nlinarith [mul_pos (show 0 < Z - 288019*s by linarith) (show 0 < Z+s by linarith)]
  apply lt_of_mul_lt_mul_left _ hs.le
  nlinarith [sq_pos_of_pos hs, pow_le_pow_left₀ hz hc 2]

#print axioms cut_bound
#print axioms level_sum
#print axioms sign_pair
#print axioms absorption
end Core709
