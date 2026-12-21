-- Gaia-14 AB b: exact-rational check of the NASA Exoplanet Archive row.
-- Source row (queried 2026-12-20, ps, default_flag=1, pl_name='Gaia-14 AB b'):
--   pl_orbper = 1344 d, pl_orbsmax = 0.0336 AU, st_mass = 0.987 M_sun.
-- Conversion: 1 yr = 365.25 d = 1461/4 d, so P_yr = 1344 * 4 / 1461 = 5376/1461.
-- a_AU = 0.0336 = 336/10000 = 21/625.  M_star = 0.987 = 987/1000.
--
-- Kepler's third law in solar units: P_yr^2 * M = a_AU^3.
-- Clearing denominators gives the integer equation
--   5376^2 * 987 * 625^3 = 21^3 * 1461^2 * 1000.
-- The first theorem proves that this equation is false.  The second proves
-- the left side is more than 350000 times the right side (the "Kepler ratio").

theorem gaia14_row_violates_kepler :
    (5376 ^ 2 * 987 * 625 ^ 3 : Nat) ≠ 21 ^ 3 * 1461 ^ 2 * 1000 := by
  decide

theorem gaia14_kepler_ratio_gt_350000 :
    (5376 ^ 2 * 987 * 625 ^ 3 : Nat) >
      350000 * (21 ^ 3 * 1461 ^ 2 * 1000) := by
  decide

-- Using the paper's total mass M_tot = 0.987 + 0.335 + 0.0194 = 1.3414 M_sun
-- (Table 10) instead of the archive's st_mass = 0.987 makes the discrepancy larger.
theorem gaia14_kepler_ratio_total_mass_gt_470000 :
    (5376 ^ 2 * 13414 * 625 ^ 3 : Nat) >
      470000 * (21 ^ 3 * 1461 ^ 2 * 10000) := by
  decide

#print axioms gaia14_row_violates_kepler
#print axioms gaia14_kepler_ratio_gt_350000
#print axioms gaia14_kepler_ratio_total_mass_gt_470000
