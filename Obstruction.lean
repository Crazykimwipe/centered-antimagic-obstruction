import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CenteredAntimagic

/-- Sum all four outer sides, then truncate both outer diagonals. -/
theorem core_diagonals (m magic inner corners diag : ℤ)
    (border : 4*magic = (m+2)*magic - inner + corners)
    (trim : diag = 2*magic - corners) : diag = m*magic - inner := by
  linarith

/-- Consecutive labels give an integral average row sum. -/
theorem row_average_integral (m t : ℤ) :
    ∃ r : ℤ, 2*r = m*(2*t+m*m+1) := by
  obtain ⟨k, hk⟩ : ∃ k : ℤ, m = 2*k ∨ m = 2*k+1 := ⟨m / 2, by omega⟩
  rcases hk with even | odd
  · subst m
    exact ⟨k*(2*t+(2*k)*(2*k)+1), by ring⟩
  · subst m
    exact ⟨(2*k+1)*(t+2*k*k+2*k+1), by ring⟩

private theorem no_unit_multiple (m k : ℤ) (hm : 2 ≤ m) (h : m*k = 1) : False := by
  by_cases pos : 1 ≤ k
  · have hle := mul_le_mul_of_nonneg_left pos (show 0 ≤ m by omega)
    linarith
  · have hle := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ m by omega) (show k ≤ 0 by omega)
    omega

/-- An integral one-cell border cannot make a consecutive-entry antimagic core magic.
The last two bounds are the extremal means after dropping its two diagonal sums. -/
theorem obstruct (m t magic r low diag : ℤ) (hm : 2 ≤ m)
    (rowMean : 2*r = m*(2*t+m*m+1))
    (border : diag = m*magic - m*r)
    (lineTotal : (m+1)*(2*low+2*m+1) = 2*m*r + diag)
    (lower : 2*low+2*m+1-2 ≤ 2*r)
    (upper : 2*r ≤ 2*low+2*m+1+2) : False := by
  let s := 2*t+m*m+1
  change 2*r = m*s at rowMean
  have gap : 2*low+2*m+1 = 2*r+1 ∨ 2*low+2*m+1 = 2*r-1 := by omega
  rcases gap with plus | minus
  · apply no_unit_multiple m (magic-r-s-1) hm
    rw [plus] at lineTotal
    linear_combination -lineTotal - border + rowMean
  · apply no_unit_multiple m (s-magic+r-1) hm
    rw [minus] at lineTotal
    linear_combination lineTotal + border - rowMean

/-- Replace the mean bounds by the endpoint and distinctness conditions on the
two diagonal sums, and derive the border identity from the four sides. -/
theorem from_diagonals (m t magic r low a b corners : ℤ) (hm : 2 ≤ m)
    (rowMean : 2*r = m*(2*t+m*m+1))
    (sides : 4*magic = (m+2)*magic - m*r + corners)
    (trim : a+b = 2*magic - corners)
    (total : (m+1)*(2*low+2*m+1) = 2*m*r + (a+b))
    (aLow : low ≤ a) (bLow : low ≤ b)
    (aHigh : a ≤ low+2*m+1) (bHigh : b ≤ low+2*m+1)
    (different : a ≠ b) : False := by
  have positive : 0 < m := by omega
  have minPair : 2*low+1 ≤ a+b := by omega
  have maxPair : a+b ≤ 2*low+4*m+1 := by omega
  apply obstruct m t magic r low (a+b) hm rowMean
      (core_diagonals m magic (m*r) corners (a+b) sides trim) total
  · by_contra! small
    have h := mul_lt_mul_of_pos_left small positive
    nlinarith only [h, total, maxPair]
  · by_contra! large
    have h := mul_lt_mul_of_pos_left large positive
    nlinarith only [h, total, minPair]

#print axioms from_diagonals

end CenteredAntimagic
