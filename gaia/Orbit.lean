import Std

/- Conditional arithmetic only. In Julian years, AU and solar masses,
   use Kepler's normalized two-body approximation a³ = M (4P/1461)².
   For a radius bound k/10000 AU and mass m/10000 solar masses,
   clear the denominators before comparing. P is in days. -/
namespace Gaia14

def radiusSide (k : Nat) := k * k * k * 1461 * 1461
def periodSide (m p : Nat) := m * p * p * 16 * 100000000

-- Even the upper end of the reported radius is incompatible with
-- the lower end of the period and the mass of the primary alone.
theorem mismatch (k m p : Nat) (hk : k ≤ 370)
    (hm : 9200 ≤ m) (hp : 1302 ≤ p) :
    radiusSide k < periodSide m p := by
  have h₁ : radiusSide k ≤ radiusSide 370 :=
    Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _
      (Nat.mul_le_mul (Nat.mul_le_mul hk hk) hk))
  have h₂ : periodSide 9200 1302 ≤ periodSide m p :=
    Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _
      (Nat.mul_le_mul (Nat.mul_le_mul hm hp) hp))
  have gap : radiusSide 370 < periodSide 9200 1302 := by decide
  exact Nat.lt_of_le_of_lt h₁ (Nat.lt_of_lt_of_le gap h₂)

-- Medians 0.987 + 0.335 + 0.0194 solar masses, period 1344 days.
theorem outerBracket :
    radiusSide 26286 < periodSide 13414 1344 ∧
    periodSide 13414 1344 < radiusSide 26287 := by decide

theorem factor :
    78 * 336 < 26286 ∧ 26287 < 79 * 336 ∧
    6100 * (336 * 336) < 26286 * 26286 := by decide

#print axioms mismatch
#print axioms outerBracket
#print axioms factor
end Gaia14
