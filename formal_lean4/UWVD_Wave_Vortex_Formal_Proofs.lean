/-
================================================================================
UNIFIED WAVE-VORTEX DYNAMICS ON VORONOI-DELAUNAY COMPLEXES (UWVD v2.1)
ALGEBRAIC IDENTITY VERIFICATION MODULE (18 UNIVERSAL ORDERED-FIELD IDENTITIES)
================================================================================
Author:       H. Pavliuk (Hryhorii Pavliuk, ORCID: 0009-0000-0899-3463)
Treatise:     Unified Wave-Vortex Dynamics on Voronoi-Delaunay Complexes (UWVD v2.1)

Scope and Transparency Statement:
  * This module verifies 18 universal algebraic identities over arbitrary ordered
    commutative fields `F` (including Q and R) using pure Lean 4.36+ (`import Std`,
    zero `sorry`, zero custom axioms, zero warnings).
  * Separate arithmetic consistency checks of Python script outputs live in
    `UWVD_Ledger_Checks.lean` (4 zero-axiom ledger checks; NOT counted as theorems).
  * The 112 inherited companion UPD theorems bundled under `Formal_Lean4_Verification/`
    are reported separately with independent audit status explicitly marked open.
  * These algebraic checks verify exact algebraic consequences of stated formulas
    and postulates; they do NOT substitute for continuum PDE/QFT existence proofs.
================================================================================
-/

import Std

namespace UWVDWaveVortex

-- ============================================================================
-- SECTION 0: ORDERED FIELD HELPER LEMMAS
-- ============================================================================

section OrderedFieldHelpers

variable {F : Type}
  [Lean.Grind.Field F] [LE F] [LT F]
  [Std.IsLinearOrder F] [Std.LawfulOrderLT F] [Lean.Grind.OrderedRing F]

omit [Std.LawfulOrderLT F] in
theorem mul_pos_of_pos {a b : F} (ha : 0 < a) (hb : 0 < b) : 0 < a * b := by
  have h := Lean.Grind.OrderedRing.mul_lt_mul_of_pos_left hb ha
  grind

theorem mul_nonneg_of_nonneg {a b : F} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a * b := by
  by_cases ha0 : a = 0
  · subst ha0; grind
  · by_cases hb0 : b = 0
    · subst hb0; grind
    · have ha' : 0 < a := by grind
      have hb' : 0 < b := by grind
      have hp : 0 < a * b := mul_pos_of_pos ha' hb'
      grind

theorem sq_nonneg (a : F) : 0 ≤ a ^ 2 := by
  have htot := Std.IsLinearPreorder.le_total (0 : F) a
  cases htot with
  | inl h =>
    have hm := mul_nonneg_of_nonneg h h
    grind
  | inr h =>
    have hn : (0 : F) ≤ -a := by grind
    have hm := mul_nonneg_of_nonneg hn hn
    grind

theorem inv_pos_of_pos {a : F} (ha : 0 < a) : 0 < (1 : F) / a := by
  have htot := Std.IsLinearPreorder.le_total (0 : F) ((1 : F) / a)
  cases htot with
  | inl h =>
    by_cases hz : (1 : F) / a = 0
    · have h1 : a * ((1 : F) / a) = 1 := by grind
      grind
    · grind
  | inr h =>
    have hn : (0 : F) ≤ -((1 : F) / a) := by grind
    have hm := mul_nonneg_of_nonneg (by grind : (0 : F) ≤ a) hn
    have h1 : a * (-((1 : F) / a)) = -(1 : F) := by grind
    grind

theorem div_pos_of_pos {a b : F} (ha : 0 < a) (hb : 0 < b) : 0 < a / b := by
  have hi := inv_pos_of_pos hb
  have hm := mul_pos_of_pos ha hi
  grind

theorem div_nonneg_of_nonneg_pos {a b : F} (ha : 0 ≤ a) (hb : 0 < b) : 0 ≤ a / b := by
  have hi := inv_pos_of_pos hb
  have hm := mul_nonneg_of_nonneg ha (by grind : (0 : F) ≤ (1 : F) / b)
  grind

end OrderedFieldHelpers

-- ============================================================================
-- SECTION 1: PART I — OPTICAL METRIC, BSW LAPSE, 4D D_4 ISOTROPY & CASIMIR
-- ============================================================================

section PartI

variable {F : Type}
  [Lean.Grind.Field F] [LE F] [LT F]
  [Std.IsLinearOrder F] [Std.LawfulOrderLT F] [Lean.Grind.OrderedRing F]

/-- Identity 1 (Ch. 1): Conformal optical metric algebraic identity and 1PN gamma_PPN = 1. -/
theorem uwvd_optical_metric_ppn_gamma_unity
    {C c0 Phi : F} (hC : 0 < C) (hc0 : 0 < c0)
    (hcap : C ^ 2 = 1 + 2 * Phi / c0 ^ 2) :
    ((1 : F) / C ^ 2) * (1 + 2 * Phi / c0 ^ 2) = 1 ∧
    (1 + 2 * Phi / c0 ^ 2) * (1 - 2 * Phi / c0 ^ 2) = 1 - 4 * Phi ^ 2 / c0 ^ 4 := by
  have hC2 : C ^ 2 ≠ 0 := by have hp := mul_pos_of_pos hC hC; grind
  have hc02 : c0 ^ 2 ≠ 0 := by have hp := mul_pos_of_pos hc0 hc0; grind
  constructor
  · rw [← hcap]; grind
  · grind

/-- Identity 2 (Ch. 1): Refractive index `n = 1/C^2` and local speed `c_loc = C^2 c0`
    obey `n * c_loc = c0` and strict Shapiro slowdown `c_loc < c0` for `0 < C < 1`. -/
theorem uwvd_optical_speed_index_and_shapiro_slowdown
    {C c0 : F} (hC0 : 0 < C) (hC1 : C < 1) (hc0 : 0 < c0) :
    ((1 : F) / C ^ 2) * (C ^ 2 * c0) = c0 ∧ C ^ 2 * c0 < c0 := by
  have hC2_pos : 0 < C ^ 2 := by have hp := mul_pos_of_pos hC0 hC0; grind
  have hdiff : 0 < (1 - C) * (1 + C) := mul_pos_of_pos (by grind) (by grind)
  have hgap : 0 < (1 - C ^ 2) * c0 := mul_pos_of_pos (by grind) hc0
  constructor <;> grind

/-- Identity 3 (Ch. 1): 1PN-exact (`beta = gamma = 1`) and 2PN temporal metric
    matching of `C(u) = (1 - u/2)/(1 + u/2)`:
    `(1 - u/2)^2 - (1 - 2u + 2u^2)(1 + u/2)^2 = -(1/2) u^3 (3 + u)`.
    Note: spatial `g_ij = C^{-2} = 1 + 2u + 2u^2 + ...` differs from isotropic Schwarzschild
    `1 + 2u + (3/2)u^2` at 2PN spatial order `O(u^2)` (Remark `ch01:rem_2pn_spatial`). -/
theorem uwvd_optical_metric_1pn_beta_2pn_temporal (u : F) :
    (1 - u / 2) ^ 2 - (1 - 2 * u + 2 * u ^ 2) * (1 + u / 2) ^ 2 =
      - ((1 : F) / 2) * u ^ 3 * (3 + u) := by
  grind

/-- Identity 4 (Ch. 1): Exact BSW relational lapse global minimization.
    For `T > 0, V > 0`, `Nstar > 0` with `Nstar^2 * V = T` globally minimizes
    `L(N) = T / N + N * V` via `L(N) - 2 Nstar V = V (N - Nstar)^2 / N >= 0`. -/
theorem uwvd_bsw_relational_lapse_global_min
    {T V Nstar N : F} (hV : 0 < V) (_hNs : 0 < Nstar) (hN : 0 < N)
    (hstat : Nstar ^ 2 * V = T) :
    (T / N + N * V) - 2 * Nstar * V = V * (N - Nstar) ^ 2 / N ∧
    2 * Nstar * V ≤ T / N + N * V := by
  have hN_ne : N ≠ 0 := by grind
  have h1 : N * (T / N + N * V - 2 * Nstar * V) = V * (N - Nstar) ^ 2 := by
    have hmul : N * (T / N) = T := by grind
    grind
  have hfact : (T / N + N * V) - 2 * Nstar * V = V * (N - Nstar) ^ 2 / N := by
    have hdiv : ∀ x y : F, N * x = y → x = y / N := by intro x y hxy; grind
    exact hdiv _ _ h1
  constructor
  · exact hfact
  · have hsq : 0 ≤ (N - Nstar) ^ 2 := sq_nonneg (N - Nstar)
    have hnum : 0 ≤ V * (N - Nstar) ^ 2 := mul_nonneg_of_nonneg (by grind) hsq
    have hq : 0 ≤ V * (N - Nstar) ^ 2 / N := div_nonneg_of_nonneg_pos hnum hN
    grind

/-- Identity 5 (Ch. 2): 3D BCC Voronoi-Delaunay circumcentric Hodge weights reproduce
    unit continuum wave speed `c_0^2 = 1` at `O(k^2)`. -/
theorem uwvd_bcc_voronoi_hodge_continuum_dispersion :
    let star0 : F := (1 : F) / 2
    let star1_ax : F := (1 : F) / 8
    let star1_dg : F := (3 : F) / 8
    (6 * star1_ax + 8 * star1_dg = (15 : F) / 4) ∧
    (2 * star1_ax * ((1 : F) / 2) + 8 * star1_dg * ((1 : F) / 2) * ((1 : F) / 4) = star0) := by
  dsimp only
  constructor <;> grind

/-- Identity 6 (Ch. 2 & Exp 9): Exact Euclidean `SO(4)` quartic rotational isotropy
    of the 4D `D_4` (24-cell) Voronoi-Delaunay root-system 5-design.
    For ANY Euclidean 4-wavevector `(k1, k2, k3, k4)`, the quartic Taylor term of
    `(2/3) sum_{i<j} (1 - cos k_i cos k_j)` equals `-(1/12)(k1^2 + k2^2 + k3^2 + k4^2)^2`
    identically. Note: Lorentzian isotropy requires Wick rotation of a 4D Euclidean lattice. -/
theorem uwvd_4d_d4_voronoi_exact_o4_isotropy (k1 k2 k3 k4 : F) :
    let qpair := fun (a b : F) => -(a ^ 4 + 6 * a ^ 2 * b ^ 2 + b ^ 4) / 24
    ((2 : F) / 3) * (qpair k1 k2 + qpair k1 k3 + qpair k1 k4 + qpair k2 k3 + qpair k2 k4 + qpair k3 k4) =
      -((1 : F) / 12) * (k1 ^ 2 + k2 ^ 2 + k3 ^ 2 + k4 ^ 2) ^ 2 := by
  dsimp only
  grind

/-- Identity 7 (Ch. 2 & Exp 9): Conversely, the 4D Simple Hypercubic lattice breaks Euclidean
    `SO(4)` at `O(k^4)` with exact defect `(1/6) sum_{i<j} k_i^2 k_j^2`. -/
theorem uwvd_4d_hypercubic_breaks_o4_isotropy (k1 k2 k3 k4 : F) :
    (-((1 : F) / 12) * (k1 ^ 4 + k2 ^ 4 + k3 ^ 4 + k4 ^ 4)) -
    (-((1 : F) / 12) * (k1 ^ 2 + k2 ^ 2 + k3 ^ 2 + k4 ^ 2) ^ 2) =
      ((1 : F) / 6) * (k1 ^ 2 * k2 ^ 2 + k1 ^ 2 * k3 ^ 2 + k1 ^ 2 * k4 ^ 2 +
                       k2 ^ 2 * k3 ^ 2 + k2 ^ 2 * k4 ^ 2 + k3 ^ 2 * k4 ^ 2) := by
  grind

/-- Identity 8 (Ch. 2 & Exp 10): Exact Casimir Euler-Maclaurin IR recovery
    (`-1/720` energy, `-1/240` force) under the canonical 4D double-quartic rational fakeon filter
    `F_LW^(2)(k^2) = (1 + s_min^2 k^4)^{-2}` (which satisfies `g'(0) = g''(0) = 0`,
    `g'''(0) = -4`, `B_4 = -1/30`, and 2-polarization prefactor `1 / (4 pi)`). -/
theorem uwvd_casimir_euler_maclaurin_exact_coefficient :
    let B4 : F := -(1 : F) / 30
    let g3 : F := -(4 : F)
    let cE : F := ((1 : F) / 4) * (-(B4 / 24) * g3)
    cE = -(1 : F) / 720 ∧ 3 * cE = -(1 : F) / 240 := by
  dsimp only
  constructor <;> grind

end PartI

-- ============================================================================
-- SECTION 2: PART II — GAUGE-INVARIANT FADDEEV-NIEMI DERRICK & SUPERTRACE
-- ============================================================================

section PartII

variable {F : Type}
  [Lean.Grind.Field F] [LE F] [LT F]
  [Std.IsLinearOrder F] [Std.LawfulOrderLT F] [Lean.Grind.OrderedRing F]

/-- Identity 9 (Ch. 3): Stationarity of the strictly gauge-invariant
    Faddeev-Niemi collective radial functional `E_FN(R) = alpha * R + b / R`
    (with `b = beta_4 * |Q_H|^{3/2} > 0`) at `alpha * R_*^2 = b`. -/
theorem uwvd_faddeev_niemi_stationary_point
    {alpha b Rstar : F} (hR : 0 < Rstar)
    (hstat : alpha * Rstar ^ 2 = b) :
    alpha - b / Rstar ^ 2 = 0 := by
  have hR2 : Rstar ^ 2 ≠ 0 := by have hp := mul_pos_of_pos hR hR; grind
  grind

/-- Identity 10 (Ch. 3): Strict convexity `E_FN''(R_*) = 2 alpha / R_* > 0`. -/
theorem uwvd_faddeev_niemi_strict_convexity
    {alpha b Rstar : F} (halpha : 0 < alpha) (hR : 0 < Rstar)
    (hstat : alpha * Rstar ^ 2 = b) :
    2 * b / Rstar ^ 3 = 2 * alpha / Rstar ∧ 0 < 2 * alpha / Rstar := by
  have hR2 : 0 < Rstar ^ 2 := by have hp := mul_pos_of_pos hR hR; grind
  have hR3 : Rstar ^ 3 ≠ 0 := by have hp := mul_pos_of_pos hR2 hR; grind
  constructor
  · grind
  · exact div_pos_of_pos (by grind : 0 < 2 * alpha) hR

/-- Identity 11 (Ch. 3): Exact 1:1 virial equipartition (`E_2(R_*) = E_4(R_*)`)
    and positive rest mass `E_* = 2 alpha R_*` (scaling as `|Q_H|^{3/4}` matching
    Vakulenko-Kapitansky when `b = beta_4 |Q_H|^{3/2}`). -/
theorem uwvd_faddeev_niemi_virial_equipartition_and_rest_mass
    {alpha b Rstar : F} (halpha : 0 < alpha) (hR : 0 < Rstar)
    (hstat : alpha * Rstar ^ 2 = b) :
    alpha * Rstar = b / Rstar ∧
    alpha * Rstar + b / Rstar = 2 * alpha * Rstar ∧
    0 < 2 * alpha * Rstar := by
  have hR_ne : Rstar ≠ 0 := by grind
  have haR : 0 < alpha * Rstar := mul_pos_of_pos halpha hR
  refine ⟨?_, ?_, ?_⟩ <;> grind

/-- Identity 12 (Ch. 3): Global non-perturbative sum-of-squares minimum of
    the gauge-invariant Faddeev-Niemi functional:
    `E_FN(R) - E_FN(R_*) = alpha (R - R_*)^2 / R >= 0` for EVERY `R > 0`. -/
theorem uwvd_faddeev_niemi_global_minimum_sos
    {alpha b Rstar R : F} (halpha : 0 < alpha) (hRstar : 0 < Rstar) (hR : 0 < R)
    (hstat : alpha * Rstar ^ 2 = b) :
    (alpha * R + b / R) - (alpha * Rstar + b / Rstar) =
      alpha * (R - Rstar) ^ 2 / R ∧
    alpha * Rstar + b / Rstar ≤ alpha * R + b / R := by
  have hR_ne : R ≠ 0 := by grind
  have hRs_ne : Rstar ≠ 0 := by grind
  have hEstar : alpha * Rstar + b / Rstar = 2 * alpha * Rstar := by grind
  have hclear : R * ((alpha * R + b / R) - (alpha * Rstar + b / Rstar)) = alpha * (R - Rstar) ^ 2 := by
    have h1 : R * (b / R) = b := by grind
    rw [hEstar]; grind
  have hfact : (alpha * R + b / R) - (alpha * Rstar + b / Rstar) = alpha * (R - Rstar) ^ 2 / R := by
    have hdiv : ∀ x y : F, R * x = y → x = y / R := by intro x y hxy; grind
    exact hdiv _ _ hclear
  constructor
  · exact hfact
  · have hsq : 0 ≤ (R - Rstar) ^ 2 := sq_nonneg (R - Rstar)
    have hnum : 0 ≤ alpha * (R - Rstar) ^ 2 := mul_nonneg_of_nonneg (by grind) hsq
    have hq : 0 ≤ alpha * (R - Rstar) ^ 2 / R := div_nonneg_of_nonneg_pos hnum hR
    grind

/-- Identity 13 (Ch. 3 & Exp 8): Universal Faddeev-Niemi breathing-mode relation
    `omega_FN^2 = (2 alpha / R_*) / M_eff > 0` and `omega_FN^2 * R_*^2 = E_* / M_eff`. -/
theorem uwvd_faddeev_niemi_breathing_frequency_relation
    {alpha Rstar Meff : F} (halpha : 0 < alpha) (hR : 0 < Rstar) (hM : 0 < Meff) :
    let E_star : F := 2 * alpha * Rstar
    let omega_sq : F := (2 * alpha / Rstar) / Meff
    0 < omega_sq ∧ omega_sq * Rstar ^ 2 = E_star / Meff := by
  dsimp only
  have h1 : 0 < 2 * alpha / Rstar := div_pos_of_pos (by grind) hR
  have h2 : 0 < (2 * alpha / Rstar) / Meff := div_pos_of_pos h1 hM
  have hR_ne : Rstar ≠ 0 := by grind
  have hM_ne : Meff ≠ 0 := by grind
  constructor
  · exact h2
  · grind

/-- Identity 14 (Ch. 3 & Exp 8): Strict outward restoring force `-E_FN'(R) > 0`
    for any radial compression `0 < R < R_*`. -/
theorem uwvd_faddeev_niemi_shock_outward_rebound
    {alpha b Rstar R : F} (halpha : 0 < alpha) (hR : 0 < R) (hcomp : R < Rstar)
    (hstat : alpha * Rstar ^ 2 = b) :
    0 < b / R ^ 2 - alpha := by
  have hR2 : 0 < R ^ 2 := by have hp := mul_pos_of_pos hR hR; grind
  have hdiff : 0 < Rstar - R := by grind
  have hsum : 0 < Rstar + R := by grind
  have hprod : 0 < (Rstar - R) * (Rstar + R) := mul_pos_of_pos hdiff hsum
  have hnum : 0 < alpha * (Rstar ^ 2 - R ^ 2) := mul_pos_of_pos halpha (by grind)
  have hq : 0 < alpha * (Rstar ^ 2 - R ^ 2) / R ^ 2 := div_pos_of_pos hnum hR2
  have hid : b / R ^ 2 - alpha = alpha * (Rstar ^ 2 - R ^ 2) / R ^ 2 := by
    have hR2_ne : R ^ 2 ≠ 0 := by grind
    rw [← hstat]; grind
  rw [hid]; exact hq

/-- Identity 15 (Ch. 2 & Ch. 4): Induced gravity supertrace `A_1` across all
    canonical and UV-matched field-content regimes (`G_bare = 0`, `N_G = 48 / A_1`):
    1. Pure `SU(3)` gluons (`N_v = 8`): `A_1 = -32 < 0` (repulsive).
    2. Minimal SM (`N_s = 4, xi = 0, N_W = 45, N_v = 12`): `A_1 = +1 => N_G = 48`.
    3. Uncompensated `SM + 3 nu_R` (`N_W = 48, xi_H = 0`): `A_1 = +4 => N_G = 12`.
    4. Pure `SM + 3 nu_R` UV-matched at `xi_H = 1/8`: `A_1 = +1 => N_G = 48`.
    5. Gauged `U(1)_{B-L}` (`SM + 3 nu_R + Z' + Phi_R`, `N_s_Phi = 2, N_v = 13`)
       UV-matched at `xi_Phi = 1/12` (`xi_H = 0`): `A_1 = +1 => N_G = 48`. -/
theorem uwvd_induced_gravity_supertrace_and_uv_matching :
    let A1 := fun (Ns xi NW Nv : F) => Ns * (1 - 6 * xi) + NW - 4 * Nv
    A1 0 0 0 8 = -32 ∧
    A1 4 0 45 12 = 1 ∧
    A1 4 0 48 12 = 4 ∧
    (48 : F) / A1 4 0 48 12 = 12 ∧
    A1 4 ((1 : F) / 8) 48 12 = 1 ∧
    (4 * (1 - 6 * (0 : F)) + 2 * (1 - 6 * ((1 : F) / 12)) + 48 - 4 * 13) = 1 := by
  dsimp only
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> grind

end PartII

-- ============================================================================
-- SECTION 3: PARTS III-V — HORIZON ENVELOPE, NEC COSMOLOGY & CLOSURE III-SE
-- ============================================================================

section PartsIIItoV

variable {F : Type}
  [Lean.Grind.Field F] [LE F] [LT F]
  [Std.IsLinearOrder F] [Std.LawfulOrderLT F] [Lean.Grind.OrderedRing F]

/-- Identity 16 (Ch. 6): Asymptotic quadrature envelope `Q_D(Z)^2 = Z^2 + Z`.
    Note: `Q_D(Z)` is the asymptotic envelope only; numerical RAR, Milky Way, and
    Solar-System evaluations use the exponential-tail response `nu_D(y) = (1 - e^{-sqrt(y)})^{-1}`
    so that the UV tail is exponentially suppressed (`log10(nu_D - 1) ~ -342` at Saturn). -/
theorem uwvd_horizon_envelope_qd_asymptotics
    {Z QD : F} (hZ : 0 < Z) (hQD : QD ^ 2 = Z ^ 2 + Z) :
    Z ^ 2 < QD ^ 2 ∧
    Z < QD ^ 2 ∧
    QD ^ 2 / Z = 1 + Z ∧
    QD ^ 2 / Z ^ 2 = 1 + 1 / Z := by
  have hZ2 : 0 < Z ^ 2 := by have hp := mul_pos_of_pos hZ hZ; grind
  refine ⟨?_, ?_, ?_, ?_⟩ <;> grind

/-- Identity 17 (Ch. 8): Strict Null Energy Condition (NEC) `rho (1 + w) >= 0` for
    unimodular phase thawing `w = -1 + dw` with `dw >= 0`. -/
theorem uwvd_unimodular_phase_thawing_nec
    {rho dw : F} (hrho : 0 < rho) (hdw : 0 ≤ dw) :
    0 ≤ rho * (1 + (-1 + dw)) := by
  have hm := mul_nonneg_of_nonneg (by grind : (0 : F) ≤ rho) hdw
  grind

end PartsIIItoV

/-- Identity 18 (Ch. 9): Closure III-SE triple-root inner horizon (`kappa_- === 0`).
    For `f(r) = (r - r_m)^3 * q(r)` with formal derivative `f'(r) = 3(r - r_m)^2 q(r) + (r - r_m)^3 q'(r)`,
    evaluating at `r = r_m` yields `f(r_m) = 0` and `kappa_- = (1/2) f'(r_m) = 0`. -/
theorem uwvd_regular_bh_closure_iii_se_zero_kappa
    {F : Type} [Lean.Grind.Field F] {r_m q0 q1 : F} :
    let f_at := (r_m - r_m) ^ 3 * q0
    let df_at := 3 * (r_m - r_m) ^ 2 * q0 + (r_m - r_m) ^ 3 * q1
    f_at = 0 ∧ ((1 : F) / 2) * df_at = 0 := by
  dsimp only
  constructor <;> grind

end UWVDWaveVortex

-- ============================================================================
-- KERNEL AXIOM AUDIT (ALL 18 UNIVERSAL ALGEBRAIC IDENTITIES: ZERO `sorryAx`!)
-- ============================================================================
#print axioms UWVDWaveVortex.uwvd_optical_metric_ppn_gamma_unity
#print axioms UWVDWaveVortex.uwvd_optical_speed_index_and_shapiro_slowdown
#print axioms UWVDWaveVortex.uwvd_optical_metric_1pn_beta_2pn_temporal
#print axioms UWVDWaveVortex.uwvd_bsw_relational_lapse_global_min
#print axioms UWVDWaveVortex.uwvd_bcc_voronoi_hodge_continuum_dispersion
#print axioms UWVDWaveVortex.uwvd_4d_d4_voronoi_exact_o4_isotropy
#print axioms UWVDWaveVortex.uwvd_4d_hypercubic_breaks_o4_isotropy
#print axioms UWVDWaveVortex.uwvd_casimir_euler_maclaurin_exact_coefficient
#print axioms UWVDWaveVortex.uwvd_faddeev_niemi_stationary_point
#print axioms UWVDWaveVortex.uwvd_faddeev_niemi_strict_convexity
#print axioms UWVDWaveVortex.uwvd_faddeev_niemi_virial_equipartition_and_rest_mass
#print axioms UWVDWaveVortex.uwvd_faddeev_niemi_global_minimum_sos
#print axioms UWVDWaveVortex.uwvd_faddeev_niemi_breathing_frequency_relation
#print axioms UWVDWaveVortex.uwvd_faddeev_niemi_shock_outward_rebound
#print axioms UWVDWaveVortex.uwvd_induced_gravity_supertrace_and_uv_matching
#print axioms UWVDWaveVortex.uwvd_horizon_envelope_qd_asymptotics
#print axioms UWVDWaveVortex.uwvd_unimodular_phase_thawing_nec
#print axioms UWVDWaveVortex.uwvd_regular_bh_closure_iii_se_zero_kappa
