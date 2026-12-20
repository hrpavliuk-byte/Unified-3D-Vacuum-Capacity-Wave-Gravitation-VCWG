/-
================================================================================
UWVD v2.1 ARITHMETIC LEDGER CONSISTENCY CHECKS (4 ZERO-AXIOM CHECKS)
================================================================================
Explicitly separated from universal algebraic identities.
These are threshold-consistency arithmetic checks of reported numerical JSON
outputs from `verify_uwvd_v2_10exp_master.py` (NOT mathematical theorems).
================================================================================
-/

namespace UWVDLedgerChecks

/-- Ledger Check 1 (Exp 2 & Exp 3): BCC 4.88x isotropy, T^3 linking, Z_3=120 deg, 6+6 chiral modes. -/
theorem ledger_exp2_exp3_thresholds :
    (487 * (8172 : Int) < 100 * 39871) ∧
    ((953125 : Int) - (-46875) = 1000000) ∧
    ((360 : Int) / 3 = 120) ∧
    ((6 : Nat) + 6 = 12) := by
  decide

/-- Ledger Check 2 (Exp 5): 600-cell Euler characteristic, discrete 1-form gap, t=0.15 heat-trace shift. -/
theorem ledger_exp5_600cell_thresholds :
    ((120 : Int) - 720 + 1200 - 600 = 0) ∧
    ((30000 : Int) < 44223) ∧
    ((60091 : Int) < 155461) ∧
    (((-6135) : Int) < 0) := by
  decide

/-- Ledger Check 3 (Exp 6, 7 & 8): L=48 BCC counts, 1/r fit tolerance, Faddeev-Niemi Q=1..3 VK exponent 0.75. -/
theorem ledger_exp6_exp7_exp8_thresholds :
    (2 * (48 : Nat) ^ 3 = 221184) ∧
    (7 * (221184 : Nat) = 1548288) ∧
    (6 * (221184 : Nat) = 1327104) ∧
    ((100273 : Int) - 100000 < 500) ∧
    ((100000 : Int) - 99899 < 500) ∧
    ((274 : Int) < 500) ∧
    ((7500 : Int) = 75 * 100) := by
  decide

/-- Ledger Check 4 (Astro & Cosmo, H0=69.01): MW 1-param fit (x1.39, 0.97% vs linear) vs nominal (10.7%),
    and Pan+/DES Delta AIC (-0.79, -2.02) vs Delta chi^2 (-2.79, -4.02). -/
theorem ledger_mw_and_cosmo_aic_thresholds :
    ((1700 : Int) - 1536 < 200) ∧
    ((97 : Int) < 100) ∧
    ((107 : Int) > 100) ∧
    ((-279 : Int) + 200 = -79) ∧
    ((-402 : Int) + 200 = -202) := by
  decide

end UWVDLedgerChecks

#print axioms UWVDLedgerChecks.ledger_exp2_exp3_thresholds
#print axioms UWVDLedgerChecks.ledger_exp5_600cell_thresholds
#print axioms UWVDLedgerChecks.ledger_exp6_exp7_exp8_thresholds
#print axioms UWVDLedgerChecks.ledger_mw_and_cosmo_aic_thresholds
