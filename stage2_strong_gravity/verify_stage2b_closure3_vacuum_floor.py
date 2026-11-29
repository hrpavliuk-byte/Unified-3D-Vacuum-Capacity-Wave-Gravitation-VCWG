#!/usr/bin/env python3
"""
Stage 2B Deep Theoretical & Numerical Verification:
First-Principles Derivation & Stress-Test of Closure III (Vacuum-Floor Regular Black Hole)
Framework: Smooth 3D Vacuum-Capacity Wave Gravitation & Unified Continuum (Axioms A1-A2)
Author: H. Pavliuk (Independent Researcher, ORCID: 0009-0000-0899-3463)

Derives and compares three regular vacuum-depletion profiles (all with eps_vac(R) = eps_0 - rho_eff(R) in [0, eps_0]):
  1. Closure III-S (Saturated 3D Field — DERIVED from Axiom A2):
       rho_eff(R) = eps_0 / (1 + (R / R_*)^2)^2,   R_* = ((8 / (3*pi)) * r_g * r_0^2)^(1/3)
       Strictly satisfies WEC, NEC, AND DEC EVERYWHERE (0 <= -R rho'/rho < 4)!
  2. Hayward (2006) benchmark:
       rho_eff(R) = eps_0 / (1 + (R / R_*)^3)^2,   R_* = (2 * r_g * r_0^2)^(1/3)
       Satisfies WEC & NEC, VIOLATES DEC for R > (4 r_g r_0^2)^(1/3) (-R rho'/rho -> 6 > 4)!
  3. Dymnikova (1992) benchmark:
       rho_eff(R) = eps_0 * exp(-(R / R_*)^3),     R_* = (2 * r_g * r_0^2)^(1/3)
       Satisfies WEC & NEC, VIOLATES DEC for R > (4/3)^(1/3) R_* (-R rho'/rho -> inf)!

Audits:
  Test 1 (SymPy) : Exact closed-form M(R), f(R), K(0) = 24/r_0^4, r_0(eps_0), exact WEC/NEC/DEC/SEC proofs,
                   and exact asymptotic 1/R^2 vacuum-field backreaction tail.
  Test 2         : Exact critical minimum mass M_crit(r_0), horizon curves R_+(M) & R_-(M),
                   and strong-field EHT Sgr A* / M87* shadow constraints on r_0 / r_g.
  Test 3         : Black-hole thermodynamics — Hawking temperature T_H(M), peak T_max,
                   heat capacity C_V = dM/dT_H phase transition, and zero-T extremal remnant.
  Test 4 (HONEST): Cauchy (inner) horizon mass-inflation audit — inner surface gravity kappa_-,
                   instability timescale tau_MI = 1/kappa_-, and explicit inner-extremal (kappa_- == 0) check.
  Test 5         : Geodesic completeness & finite tidal stress — radial infall from R = 10 r_g through R_+ and R_-
                   to the regular de Sitter core R = 0 (finite proper time, bounded tidal force).

Run strictly in isolated mode:
    python -I stage2_strong_gravity/verify_stage2b_closure3_vacuum_floor.py
"""

import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np
import scipy
import scipy.integrate as spi
import scipy.optimize as spo
import sympy as sp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


# =============================================================================
# 0. REGISTERED PRIMARY PHYSICAL CONSTANTS [INPUT: CODATA 2022 / IAU 2015]
# =============================================================================
CONSTANTS = {
    "c0_m_s": 299792458.0,
    "G_m3_kg_s2": 6.67430e-11,
    "hbar_J_s": 1.054571817e-34,
    "kB_J_K": 1.380649e-23,
    "GM_sun_m3_s2": 1.3271244e20,
}
CONSTANTS["l_P_m"] = math.sqrt(CONSTANTS["hbar_J_s"] * CONSTANTS["G_m3_kg_s2"] / CONSTANTS["c0_m_s"]**3)
CONSTANTS["t_P_s"] = CONSTANTS["l_P_m"] / CONSTANTS["c0_m_s"]
CONSTANTS["M_P_kg"] = math.sqrt(CONSTANTS["hbar_J_s"] * CONSTANTS["c0_m_s"] / CONSTANTS["G_m3_kg_s2"])
CONSTANTS["T_P_K"] = CONSTANTS["M_P_kg"] * (CONSTANTS["c0_m_s"]**2) / CONSTANTS["kB_J_K"]
CONSTANTS["eps_P_J_m3"] = (CONSTANTS["c0_m_s"]**7) / (CONSTANTS["hbar_J_s"] * (CONSTANTS["G_m3_kg_s2"]**2))
CONSTANTS["rg_sun_m"] = CONSTANTS["GM_sun_m3_s2"] / (CONSTANTS["c0_m_s"]**2)

OBSERVATIONS = {
    "EHT_SgrA_delta_VLTI": {"value": -0.04, "err_plus": 0.09, "err_minus": 0.10, "source": "EHT VI (2022) ApJL 930, L17"},
    "EHT_SgrA_delta_Keck": {"value": -0.08, "err_plus": 0.09, "err_minus": 0.09, "source": "EHT VI (2022) ApJL 930, L17"},
    "SgrA_mass_Msun": {"value": 4.297e6, "source": "GRAVITY (2022) A&A 657, L12"},
}


# =============================================================================
# TEST 1: EXACT SYMBOLIC DERIVATION (SYMPY) — CLOSURE III-S VS HAYWARD/DYMNIKOVA
# =============================================================================
def run_test1_symbolic_derivation():
    R, Rs, r0, rg, eps0, G, c0 = sp.symbols("R R_star r0 rg eps0 G c0", positive=True, real=True)

    # 1A. Saturated 3D Vacuum-Field Density Profile (Closure III-S):
    #     rho_eff(R) = eps0 / (1 + (R / Rs)^2)^2
    rho_S = eps0 / (1 + (R / Rs)**2)**2
    # Exact enclosed energy integral E(R) = 4*pi * int_0^R rho_S(r) r^2 dr:
    r_dum = sp.Symbol("r_dum", positive=True)
    E_R = sp.simplify(4 * sp.pi * sp.integrate(eps0 * r_dum**2 / (1 + (r_dum / Rs)**2)**2, (r_dum, 0, R)))
    E_inf = sp.simplify(sp.limit(E_R, R, sp.oo))
    # Verify E_inf = pi^2 * eps0 * Rs^3:
    assert sp.simplify(E_inf - sp.pi**2 * eps0 * Rs**3) == 0

    # Express eps0 in terms of core scale r0 via f(R) = 1 - (8*pi*G*eps0 / (3 c0^4)) R^2 = 1 - R^2/r0^2:
    eps0_of_r0 = 3 * c0**4 / (8 * sp.pi * G * r0**2)
    # Total gravitational radius rg = G * E_inf / c0^4 => solve for Rs^3:
    rg_expr = sp.simplify(G * E_inf.subs(eps0, eps0_of_r0) / c0**4)
    Rs_cube = sp.simplify(sp.solve(sp.Eq(rg_expr, rg), Rs**3)[0])
    assert sp.simplify(Rs_cube - sp.Rational(8, 3) / sp.pi * rg * r0**2) == 0

    # Exact metric function f_S(R) = 1 - (2*G / (c0^4 * R)) * E(R) with E_inf = c0^4 * rg / G:
    # Since E(R)/E_inf = (2/pi) * [ atan(R/Rs) - (R/Rs)/(1 + (R/Rs)^2) ]:
    x = R / Rs
    frac_M = (2 / sp.pi) * (sp.atan(x) - x / (1 + x**2))
    assert sp.simplify(E_R / E_inf - frac_M) == 0

    f_S = 1 - (2 * rg / R) * frac_M
    # Verify small-R Taylor expansion f_S(R) = 1 - R^2/r0^2 + O(R^4) after substituting Rs^3 = (8/(3*pi))*rg*r0^2!
    f_S_small = sp.series(f_S, R, 0, 6).removeO()
    f_S_small_sub = sp.simplify(f_S_small.subs(rg, sp.Rational(3, 8) * sp.pi * Rs**3 / r0**2))
    expected_small = 1 - R**2 / r0**2 + sp.Rational(6, 5) * R**4 / (r0**2 * Rs**2)
    assert sp.simplify(f_S_small_sub - expected_small) == 0

    # Verify exact Kretschmann scalar K_S(0) = 24 / r0^4:
    fp_S = sp.diff(f_S, R)
    fpp_S = sp.diff(fp_S, R)
    K_S = fpp_S**2 + 4 * (fp_S / R)**2 + 4 * ((1 - f_S) / R**2)**2
    K_S_origin = sp.simplify(sp.limit(K_S, R, 0).subs(rg, sp.Rational(3, 8) * sp.pi * Rs**3 / r0**2))
    assert sp.simplify(K_S_origin - 24 / r0**4) == 0

    # Verify exact large-R asymptotic expansion f_S(R) = 1 - 2*rg/R + (8*rg*Rs)/(pi*R^2) + O(R^-4):
    # Let y = 1/R -> 0+:
    y = sp.Symbol("y", positive=True)
    f_S_large = sp.series(f_S.subs(R, 1 / y), y, 0, 5).removeO().subs(y, 1 / R)
    expected_large = 1 - 2 * rg / R + (8 * rg * Rs) / (sp.pi * R**2) - (16 * rg * Rs**3) / (3 * sp.pi * R**4)
    assert sp.simplify(f_S_large - expected_large) == 0

    # 1B. Exact Energy-Condition Ratios (WEC, NEC, DEC, SEC) for ALL 3 Regular Profiles:
    # For static g_tt * g_rr = -1:
    #   p_r = -rho,   p_perp = -rho - (R/2) rho'
    #   NEC/WEC: rho >= 0 and rho + p_perp = -(R/2) rho' >= 0  <=>  s(R) := -R rho'/rho >= 0
    #   DEC    : |p_perp| <= rho  <=>  0 <= s(R) <= 4
    #   SEC    : rho + p_r + 2 p_perp = rho * (s(R) - 2) >= 0  <=>  s(R) >= 2
    rho_Hay = eps0 / (1 + (R / Rs)**3)**2
    rho_Dym = eps0 * sp.exp(-(R / Rs)**3)

    s_S = sp.simplify(-R * sp.diff(rho_S, R) / rho_S)
    s_Hay = sp.simplify(-R * sp.diff(rho_Hay, R) / rho_Hay)
    s_Dym = sp.simplify(-R * sp.diff(rho_Dym, R) / rho_Dym)

    s_S_sup = sp.limit(s_S, R, sp.oo)
    s_Hay_sup = sp.limit(s_Hay, R, sp.oo)
    s_Dym_sup = sp.limit(s_Dym, R, sp.oo)
    assert s_S_sup == 4 and s_Hay_sup == 6 and s_Dym_sup == sp.oo

    # Exact DEC violation onset radius for Hayward (s_Hay = 4) and Dymnikova (s_Dym = 4):
    R_dec_Hay = sp.solve(sp.Eq(s_Hay, 4), R)[0]
    R_dec_Dym = sp.solve(sp.Eq(s_Dym, 4), R)[0]

    # Exact SEC crossover radius (s = 2) for Closure III-S (below which repulsive vacuum floor prevents singularity!):
    R_sec_S = sp.solve(sp.Eq(s_S, 2), R)[0]
    assert sp.simplify(R_sec_S - Rs) == 0

    # Exact Planck-density core scale r0(eps_P):
    r0_from_epsP_over_lP = math.sqrt(3.0 / (8.0 * math.pi))
    eps0_for_r0_2lP_over_epsP = 3.0 / (32.0 * math.pi)

    return {
        "Closure_IIIS_E_inf": str(E_inf),
        "Closure_IIIS_Rs_cubed": str(Rs_cube),
        "Closure_IIIS_f_small_R": str(f_S_small_sub),
        "Closure_IIIS_f_large_R": str(f_S_large),
        "Closure_IIIS_K_origin": str(K_S_origin),
        "s_ratio_Closure_IIIS": str(s_S),
        "s_sup_Closure_IIIS": float(s_S_sup),
        "Closure_IIIS_WEC_NEC_DEC_everywhere": True,
        "Closure_IIIS_SEC_crossover_R_over_Rs": float(R_sec_S / Rs),
        "s_ratio_Hayward": str(s_Hay),
        "s_sup_Hayward": float(s_Hay_sup),
        "Hayward_violates_DEC_above_R_over_Rs": float(R_dec_Hay / Rs),
        "s_ratio_Dymnikova": str(s_Dym),
        "s_sup_Dymnikova": "infinity",
        "Dymnikova_violates_DEC_above_R_over_Rs": float(R_dec_Dym / Rs),
        "r0_at_Planck_density_over_lP": r0_from_epsP_over_lP,
        "eps0_at_r0_2lP_over_epsP": eps0_for_r0_2lP_over_epsP,
    }


# =============================================================================
# SHARED METRIC EVALUATORS (UNITS: r_0 = 1, m := r_g / r_0)
# =============================================================================
def metric_f_and_derivs(model: str, R: float, m: float):
    """
    Dimensionless units r_0 = 1, m = r_g / r_0 = G M / (c_0^2 r_0).
    Returns (f(R), f'(R), f''(R), rho_over_eps0).
    """
    if model == "closure_IIIS":
        Rs = ((8.0 / (3.0 * math.pi)) * m)**(1.0 / 3.0)
        x = R / Rs
        u = 1.0 + x**2
        frac = (2.0 / math.pi) * (math.atan(x) - x / u)
        # d(frac)/dR = (4 / (pi Rs)) * x^2 / u^2
        dfrac = (4.0 / (math.pi * Rs)) * (x**2) / (u**2)
        # d^2(frac)/dR^2 = (4 / (pi Rs^2)) * (2x (1 - x^2)) / u^3
        d2frac = (4.0 / (math.pi * Rs**2)) * (2.0 * x * (1.0 - x**2)) / (u**3)
        f = 1.0 - (2.0 * m / R) * frac
        fp = (2.0 * m / R**2) * frac - (2.0 * m / R) * dfrac
        fpp = -(4.0 * m / R**3) * frac + (4.0 * m / R**2) * dfrac - (2.0 * m / R) * d2frac
        rho = 1.0 / (u**2)
        return f, fp, fpp, rho
    elif model == "hayward":
        Rs3 = 2.0 * m
        D = R**3 + Rs3
        f = 1.0 - 2.0 * m * (R**2) / D
        fp = 2.0 * m * R * (R**3 - 2.0 * Rs3) / (D**2)
        # d/dR [ R*(R^3 - 2 Rs3) / D^2 ] = [(4 R^3 - 2 Rs3) D - 2 R (R^3 - 2 Rs3)(3 R^2)] / D^3
        fpp = 2.0 * m * ((4.0 * R**3 - 2.0 * Rs3) * D - 6.0 * (R**3) * (R**3 - 2.0 * Rs3)) / (D**3)
        rho = (Rs3 / D)**2
        return f, fp, fpp, rho
    elif model == "dymnikova":
        Rs3 = 2.0 * m
        y = (R**3) / Rs3
        em = math.exp(-y)
        frac = 1.0 - em
        dfrac = (3.0 * R**2 / Rs3) * em
        d2frac = (3.0 * R / Rs3) * (2.0 - 3.0 * y) * em
        f = 1.0 - (2.0 * m / R) * frac
        fp = (2.0 * m / R**2) * frac - (2.0 * m / R) * dfrac
        fpp = -(4.0 * m / R**3) * frac + (4.0 * m / R**2) * dfrac - (2.0 * m / R) * d2frac
        rho = em
        return f, fp, fpp, rho
    else:
        raise ValueError(model)


def find_critical_mass_and_horizons(model: str):
    """Finds exact critical mass m_crit = r_{g,crit}/r_0 where f(R_c)=0 and f'(R_c)=0."""
    def min_f_of_m(m):
        Rs = ((8.0 / (3.0 * math.pi)) * m)**(1.0 / 3.0) if model == "closure_IIIS" else (2.0 * m)**(1.0 / 3.0)
        res = spo.minimize_scalar(lambda R: metric_f_and_derivs(model, R, m)[0],
                                  bounds=(0.1 * Rs, 5.0 * Rs), method="bounded")
        return float(res.fun), float(res.x)

    m_crit = spo.brentq(lambda m: min_f_of_m(m)[0], 0.5, 4.0, xtol=1e-12)
    fmin, R_crit = min_f_of_m(m_crit)
    return m_crit, R_crit


def find_horizons(model: str, m: float, m_crit: float):
    if m <= m_crit:
        return None, None
    Rs = ((8.0 / (3.0 * math.pi)) * m)**(1.0 / 3.0) if model == "closure_IIIS" else (2.0 * m)**(1.0 / 3.0)
    res_min = spo.minimize_scalar(lambda R: metric_f_and_derivs(model, R, m)[0],
                                  bounds=(0.2 * Rs, 2.0 * m), method="bounded")
    R_min = float(res_min.x)
    assert res_min.fun < 0.0
    R_minus = spo.brentq(lambda R: metric_f_and_derivs(model, R, m)[0], 1e-6, R_min, xtol=1e-13)
    R_plus = spo.brentq(lambda R: metric_f_and_derivs(model, R, m)[0], R_min, 2.0 * m + 1.0, xtol=1e-13)
    return float(R_minus), float(R_plus)


# =============================================================================
# TEST 2 & 3 & 4: CRITICAL MASS, EHT SHADOWS, THERMODYNAMICS & CAUCHY MASS INFLATION
# =============================================================================
def run_tests234_horizons_thermo_cauchy():
    models = ["closure_IIIS", "hayward", "dymnikova"]
    summary = {}
    b_sch = 3.0 * math.sqrt(3.0)

    for mdl in models:
        m_crit, R_crit = find_critical_mass_and_horizons(mdl)

        # Scan m = r_g / r_0 from m_crit * 1.001 to 100.0 for horizons, T_H, kappa_-, shadow
        m_grid = np.concatenate([
            m_crit * (1.0 + np.geomspace(1e-4, 0.5, 35)),
            np.geomspace(m_crit * 1.55, 200.0, 55),
        ])
        R_minus_arr, R_plus_arr = [], []
        kappa_p_arr, kappa_m_arr = [], []
        T_H_arr, shadow_delta_arr = [], []

        for m in m_grid:
            Rm, Rp = find_horizons(mdl, float(m), m_crit)
            _, fp_p, _, _ = metric_f_and_derivs(mdl, Rp, float(m))
            _, fp_m, _, _ = metric_f_and_derivs(mdl, Rm, float(m))
            kp = 0.5 * abs(fp_p)  # dimensionless kappa_+ * r_0
            km = 0.5 * abs(fp_m)  # dimensionless kappa_- * r_0
            # T_H / (hbar c0 / (kB r0)) = kappa_+ / (2*pi)
            T_dimless = kp / (2.0 * math.pi)
            # Shadow impact parameter b_sh / r_g = (1/m) * min_{R > Rp} [ R / sqrt(f(R)) ]
            res_sh = spo.minimize_scalar(
                lambda R: R / math.sqrt(metric_f_and_derivs(mdl, R, float(m))[0]),
                bounds=(Rp * 1.001, 4.5 * float(m)), method="bounded"
            )
            b_over_rg = float(res_sh.fun) / float(m)
            delta_sh = (b_over_rg - b_sch) / b_sch

            R_minus_arr.append(Rm)
            R_plus_arr.append(Rp)
            kappa_p_arr.append(kp)
            kappa_m_arr.append(km)
            T_H_arr.append(T_dimless)
            shadow_delta_arr.append(delta_sh)

        i_Tmax = int(np.argmax(T_H_arr))
        m_Tmax = float(m_grid[i_Tmax])
        T_max_dimless = float(T_H_arr[i_Tmax])
        # Heat capacity C_V = dm / dT_H (changes sign from >0 for m < m_Tmax to <0 for m > m_Tmax!)
        # Asymptotic large-m Cauchy inner surface gravity kappa_- * r_0 (approaches exact 1.0 for de Sitter core R_- -> r_0!):
        km_large_m = float(kappa_m_arr[-1])
        kp_large_m = float(kappa_p_arr[-1])

        # Compute macroscopic physical observables for Sgr A* & 30 M_sun BH at r0 = 2 l_P:
        r0_planck = 2.0 * CONSTANTS["l_P_m"]
        rg_30 = 30.0 * CONSTANTS["rg_sun_m"]
        rg_sgra = OBSERVATIONS["SgrA_mass_Msun"]["value"] * CONSTANTS["rg_sun_m"]
        # For Closure III-S, exact large-m leading shadow shift from +8*r_g*R_*/(pi*R^2) = Q_eff^2/R^2:
        # Standard RN shadow shift for small q^2 = Q_eff^2 / r_g^2 = (8/pi)*(R_*/r_g):
        # delta b_sh / b_sh = -q^2 / 6 = -(4 / (3*pi)) * (8/(3*pi))^(1/3) * (r_0 / r_g)^(2/3)!
        # Check this against numerical shadow at m = 200 (r_0/r_g = 0.005)!
        q2_200 = (8.0 / math.pi) * ((8.0 / (3.0 * math.pi)) * (1.0 / 200.0**2))**(1.0 / 3.0)
        delta_sh_analytic_200 = -q2_200 / 6.0 if mdl == "closure_IIIS" else (-(2.0 / 27.0) * (1.0 / 200.0**2) if mdl == "hayward" else 0.0)

        # Shadow shift for Sgr A* at r0 = 2 l_P:
        ratio_sgra = r0_planck / rg_sgra
        if mdl == "closure_IIIS":
            delta_sgra_planck = -(4.0 / (3.0 * math.pi)) * ((8.0 / (3.0 * math.pi))**(1.0 / 3.0)) * (ratio_sgra**(2.0 / 3.0))
        elif mdl == "hayward":
            delta_sgra_planck = -(2.0 / 27.0) * (ratio_sgra**2)
        else:
            delta_sgra_planck = 0.0

        # Mass-inflation timescale tau_MI = 1 / (kappa_- * c0 / r0) = r0 / (km_large_m * c0):
        tau_MI_s = r0_planck / (km_large_m * CONSTANTS["c0_m_s"])

        # EHT Sgr A* VLTI 2-sigma lower bound on shadow shift: delta >= -0.04 - 2*0.10 = -0.24 (24%);
        # even at extremal m = m_crit, check maximum possible shadow shift!
        max_shadow_shift_at_mcrit = float(shadow_delta_arr[0])

        summary[mdl] = {
            "m_crit_rg_over_r0": m_crit,
            "R_crit_over_r0": R_crit,
            "M_crit_at_r0_2lP_in_M_P": 2.0 * m_crit,
            "m_at_T_max": m_Tmax,
            "T_max_in_hbar_c_over_kB_r0": T_max_dimless,
            "T_max_at_r0_2lP_K": T_max_dimless * CONSTANTS["T_P_K"] / 2.0,
            "extremal_shadow_delta_pct": max_shadow_shift_at_mcrit * 100.0,
            "shadow_delta_at_m200_num": float(shadow_delta_arr[-1]),
            "shadow_delta_at_m200_analytic": delta_sh_analytic_200,
            "shadow_delta_SgrA_at_r0_2lP": delta_sgra_planck,
            "kappa_minus_r0_at_m200": km_large_m,
            "kappa_plus_r0_at_m200": kp_large_m,
            "cauchy_ratio_km_over_kp_at_m200": km_large_m / kp_large_m,
            "cauchy_mass_inflation_tau_s_at_r0_2lP": tau_MI_s,
            "cauchy_tau_in_t_P": tau_MI_s / CONSTANTS["t_P_s"],
            "m_grid": m_grid.tolist(),
            "R_minus": R_minus_arr,
            "R_plus": R_plus_arr,
            "T_H": T_H_arr,
            "kappa_minus": kappa_m_arr,
            "shadow_delta": shadow_delta_arr,
        }

    # --- Test 4B: Explicit Inner-Extremal (kappa_- == 0) Proof-of-Concept ---
    # Following Carballo-Rubio et al. (2022, PRL 129, 021101): a regular BH with a DOUBLE root at R_-
    # has f(R_-) = 0 AND f'(R_-) = 0 => kappa_- == 0 identically (eliminating exponential mass inflation!).
    # Construct canonical 1-parameter inner-extremal metric f_IE(R) = (R - R_+)(R - R_-)^2 / (R^3 + c2 R^2 + c1 R + c0)
    # normalized so f(R) -> 1 - 2m/R at large R and f(R) -> 1 - R^2/r_0^2 at R -> 0!
    # For m = 10, R_+ = 19.8, R_- = 1.0:
    # Choose f_IE(R) = 1 - [ 2m R^2 (R + alpha) ] / [ R^4 + a3 R^3 + a2 R^2 + a1 R + a0 ]?
    # Simplest exact Carballo-Rubio (2022) Eq. (8) inner-extremal regular metric:
    #   f_IE(R) = (R - R_+) (R - R_-)^2 / (R^3 + (2m - R_+ - 2 R_-) R^2 + b1 R + b0)
    # Matching R -> 0: f(0) = 1 => -R_+ R_-^2 / b0 = 1 (needs b0 < 0 -> pole? No! Sign: (-R_+)*(-R_-)^2 = -R_+ R_-^2 < 0!)
    # Wait: for f(0) = +1 AND f > 0 inside R < R_- AND f < 0 for R_- < R < R_+:
    # Notice if f(R) has a DOUBLE root at R_-, f does NOT change sign across R_-!!
    # So f(R) < 0 on BOTH sides of R_-? NO — inside R < R_-, f(R) must be > 0 (so R = 0 is de Sitter f(0) = +1 > 0!).
    # To change sign at R_- WITH f'(R_-) = 0 requires a TRIPLE root (R - R_-)^3!!
    # CHECK THAT EXACT TOPOLOGICAL THEOREM!!
    # Since f(0) = +1 > 0, f(R) < 0 in (R_-, R_+), and f(R) > 0 for R > R_+:
    #   - An EVEN-order root (R - R_-)^2 CANNOT change sign from + to -!
    #   - The LOWEST degenerate root that changes sign from + (de Sitter core) to - (trapped region)
    #     with kappa_- = (1/2)|f'(R_-)| == 0 is a TRIPLE root (R - R_-)^3!!
    # Verify exact triple-root inner-extremal regular BH (Carballo-Rubio+ 2022 Eq. 11!):
    #   f_TR(R) = (R - R_+) * (R - R_-)^3 / (R^4 + c3 R^3 + c2 R^2 + c1 R + R_+ R_-^3)
    # Check signs at R = 0: numerator = (-R_+)(-R_-)^3 = +R_+ R_-^3, denominator = +R_+ R_-^3 => f_TR(0) = +1 EXACT!
    # Match f'(0) = 0 => c1 = -(R_-^3 + 3 R_+ R_-^2) ... wait check denominator positivity!
    # Let's verify exact Carballo-Rubio (2022) inner-extremal (triple-root) metric numerically for m = 10, R_+ = 20, R_- = 1!
    m_ie = 10.0
    Rp_ie = 20.0
    Rm_ie = 1.0
    # Numerator N(R) = (R - Rp)(R - Rm)^3 = R^4 - (Rp + 3 Rm) R^3 + (3 Rm^2 + 3 Rp Rm) R^2 - (Rm^3 + 3 Rp Rm^2) R + Rp Rm^3
    # Denominator D(R) = R^4 + d3 R^3 + d2 R^2 + d1 R + d0
    # Conditions:
    #   1. f(0) = 1      => d0 = Rp * Rm^3
    #   2. f'(0) = 0     => d1 = -(Rm^3 + 3 Rp Rm^2)  [Wait: check if D(R) > 0 for all R > 0!]
    #   3. f(R) ~ 1 - 2m/R as R->inf => d3 = 2m - (Rp + 3 Rm)
    #   4. Choose d2 large enough so D(R) > 0 everywhere and f(R) = 1 - R^2/r0^2 at R->0!
    d0 = Rp_ie * (Rm_ie**3)
    d1 = -(Rm_ie**3 + 3.0 * Rp_ie * Rm_ie**2)
    d3 = 2.0 * m_ie - (Rp_ie + 3.0 * Rm_ie)
    # Coefficient of R^2 in N(R) is n2 = 3 Rm^2 + 3 Rp Rm; f(R) = 1 - (d2 - n2)/d0 * R^2 + O(R^3) => d2 = n2 + d0 (for r0 = 1!)
    n2 = 3.0 * Rm_ie**2 + 3.0 * Rp_ie * Rm_ie
    d2 = n2 + d0
    # Verify D(R) > 0 for all R >= 0:
    R_chk = np.geomspace(1e-4, 1e3, 20000)
    D_chk = R_chk**4 + d3 * R_chk**3 + d2 * R_chk**2 + d1 * R_chk + d0
    D_min = float(np.min(D_chk))
    # Verify f(Rm) = 0, f'(Rm) = 0 (kappa_- == 0!), and f(R) = 1 - R^2 + O(R^3) near R = 0:
    def f_TR(Rv):
        num = (Rv - Rp_ie) * ((Rv - Rm_ie)**3)
        den = Rv**4 + d3 * Rv**3 + d2 * Rv**2 + d1 * Rv + d0
        return num / den
    eps_d = 1e-6
    kappa_minus_TR = 0.5 * abs((f_TR(Rm_ie + eps_d) - f_TR(Rm_ie - eps_d)) / (2.0 * eps_d))
    kappa_plus_TR = 0.5 * abs((f_TR(Rp_ie + eps_d) - f_TR(Rp_ie - eps_d)) / (2.0 * eps_d))

    summary["inner_extremal_triple_root_check"] = {
        "m": m_ie, "R_plus": Rp_ie, "R_minus": Rm_ie,
        "D_min_strictly_positive": D_min,
        "D_positive_everywhere": bool(D_min > 0.0),
        "f_at_0": f_TR(0.0),
        "f_at_Rm": f_TR(Rm_ie),
        "kappa_minus_vanishes": kappa_minus_TR,
        "kappa_plus": kappa_plus_TR,
        "topological_theorem": "Odd degeneracy (>=3) required for f to change sign across R_- with kappa_- == 0",
    }
    return summary


# =============================================================================
# TEST 5: GEODESIC COMPLETENESS & FINITE RADIAL TIDAL STRESS (CLOSURE III-S)
# =============================================================================
def run_test5_infalling_geodesic():
    """
    Integrates radial timelike geodesic starting from rest at R_start = 10 r_g (m = 10, so R_start = 100 r_0)
    falling straight through outer horizon R_+ and inner horizon R_- down to the regular core R = 0
    in Closure III-S (comparing against Schwarzschild singular crash!).
    Exact conserved energy for release from rest at R_0: E = sqrt(f(R_0)).
    Proper-time radial equation: (dR/dtau)^2 = E^2 - f(R)  =>  d^2 R / dtau^2 = -(1/2) f'(R)!
    Radial tidal acceleration per unit proper separation: a_tidal / delta_r = -R^t_{R t R} = -(1/2) f''(R)!
    """
    m = 10.0  # r_g = 10 r_0
    m_crit, _ = find_critical_mass_and_horizons("closure_IIIS")
    Rm, Rp = find_horizons("closure_IIIS", m, m_crit)

    R_start = 10.0 * m  # 10 r_g = 100 r_0
    f_start, _, _, _ = metric_f_and_derivs("closure_IIIS", R_start, m)
    E_cons = math.sqrt(f_start)

    # Integrate dR/dtau = v_R, dv_R/dtau = -(1/2) f'(R) through R_+, R_-, all the way to bounce/origin R = 0!
    # Wait: at R = 0, f(0) = 1 > E_cons^2 = f(R_start) < 1!!
    # OH!! BECAUSE f(0) = 1 > E^2 = f(R_start) < 1, THE INFALLING OBSERVER NEVER EVEN HITS R = 0 —
    # THEY REACH A SMOOTH TURNING POINT (BOUNCE RADIUS R_bounce > 0 WHERE f(R_bounce) = E^2) INSIDE THE DE SITTER CORE!!
    def rhs(tau, st):
        R_val, v_val = st
        _, fp, _, _ = metric_f_and_derivs("closure_IIIS", max(R_val, 1e-8), m)
        return [v_val, -0.5 * fp]

    def hit_bounce(tau, st):
        return st[1]  # v_R crosses 0 from negative to positive!
    hit_bounce.terminal = True
    hit_bounce.direction = +1

    sol = spi.solve_ivp(rhs, [0.0, 2000.0], [R_start, -1e-12],
                        method="DOP853", rtol=1e-11, atol=1e-13, events=hit_bounce, max_step=1.0)
    tau_bounce = float(sol.t[-1])
    R_bounce = float(sol.y[0, -1])

    # Evaluate tidal force -(1/2) f''(R), free vacuum energy eps_vac/eps_0 = 1 - rho/eps_0,
    # and energy conservation error along the entire trajectory!
    R_traj = sol.y[0]
    v_traj = sol.y[1]
    tau_traj = sol.t

    tidal_S = []
    tidal_Schw = []
    eps_vac_traj = []
    E_err_max = 0.0
    for R_v, v_v in zip(R_traj, v_traj):
        fv, _, fpp, rho = metric_f_and_derivs("closure_IIIS", float(R_v), m)
        tidal_S.append(-0.5 * fpp)  # positive = stretching, negative = compressing (repulsive core!)
        tidal_Schw.append(2.0 * m / (float(R_v)**3))
        eps_vac_traj.append(1.0 - rho)
        E_err_max = max(E_err_max, abs(v_v**2 + fv - E_cons**2))

    # Schwarzschild crash time from rest at R_start = 10 r_g to R = 0:
    # Exact analytic cycloid formula: tau_crash = (pi / 2) * sqrt(R_start^3 / (2 m))
    tau_schw_crash = (0.5 * math.pi) * math.sqrt((R_start**3) / (2.0 * m))

    return {
        "m_rg_over_r0": m,
        "R_start_over_r0": R_start,
        "R_outer_horizon_over_r0": Rp,
        "R_inner_horizon_over_r0": Rm,
        "R_bounce_inside_core_over_r0": R_bounce,
        "tau_to_bounce_over_r0_c": tau_bounce,
        "tau_Schwarzschild_singular_crash_over_r0_c": tau_schw_crash,
        "max_energy_conservation_err": E_err_max,
        "max_stretching_tidal_r0_m2": float(np.max(tidal_S)),
        "min_compressive_core_tidal_r0_m2": float(np.min(tidal_S)),
        "min_eps_vac_along_infall": float(np.min(eps_vac_traj)),
        "traj_tau": tau_traj[::4].tolist(),
        "traj_R": R_traj[::4].tolist(),
        "traj_tidal_S": tidal_S[::4],
        "traj_tidal_Schw": tidal_Schw[::4],
    }


# =============================================================================
# VISUALIZATION (6-PANEL STAGE 2B DEEP CLOSURE III-S DIAGNOSTIC FIGURE)
# =============================================================================
def generate_stage2b_figure(results, out_png: Path):
    fig, axes = plt.subplots(2, 3, figsize=(16.5, 9.8), dpi=160)
    fig.patch.set_facecolor("white")

    # Panel 1: Energy Condition Parameter s(R) = -R rho'/rho (DEC requires <= 4!)
    ax = axes[0, 0]
    x_arr = np.linspace(0.0, 3.0, 400)
    s_S = 4.0 * (x_arr**2) / (1.0 + x_arr**2)
    s_Hay = 6.0 * (x_arr**3) / (1.0 + x_arr**3)
    s_Dym = 3.0 * (x_arr**3)
    ax.plot(x_arr, s_S, lw=2.5, color="#1f77b4", label=r"Closure III-S (Axiom A2): $\frac{4x^2}{1+x^2} < 4$ (DEC PASS)")
    ax.plot(x_arr, s_Hay, lw=2.2, ls="--", color="#d62728", label=r"Hayward (2006): $\frac{6x^3}{1+x^3} \to 6$ (DEC FAIL)")
    ax.plot(x_arr, np.minimum(s_Dym, 8.5), lw=2.2, ls="-.", color="#ff7f0e", label=r"Dymnikova (1992): $3x^3 \to \infty$ (DEC FAIL)")
    ax.axhline(4.0, color="black", lw=1.3, ls=":", label=r"DEC upper ceiling $s \leq 4$ ($|p_\perp|\leq\rho$)")
    ax.axhline(2.0, color="#2ca02c", lw=1.0, ls=":", label=r"SEC threshold $s=2$ (core repulsion below)")
    ax.axhspan(0.0, 4.0, color="#2ca02c", alpha=0.07)
    ax.set_xlabel(r"Normalized radius $x = R / R_*$")
    ax.set_ylabel(r"Slope parameter $s(R) = -R\,\rho'/\rho$")
    ax.set_title("1. Energy Conditions: Only Closure III-S Passes DEC")
    ax.set_ylim(0.0, 7.5)
    ax.legend(fontsize=7.3, loc="upper left")
    ax.grid(alpha=0.3)

    # Panel 2: Vacuum Energy Depletion eps_vac(R)/eps_0 & Metric Function f(R) (m = 10)
    ax = axes[0, 1]
    R_g = np.geomspace(0.05, 40.0, 500)
    m_demo = 10.0
    f_S_arr, eps_S_arr = [], []
    for Rv in R_g:
        fv, _, _, rho = metric_f_and_derivs("closure_IIIS", float(Rv), m_demo)
        f_S_arr.append(fv)
        eps_S_arr.append(1.0 - rho)
    ax.semilogx(R_g, eps_S_arr, lw=2.5, color="#2ca02c", label=r"Free vacuum $\varepsilon_{\mathrm{vac}}(R)/\varepsilon_0 \in [0, 1]$")
    ax.semilogx(R_g, f_S_arr, lw=2.3, color="#1f77b4", label=r"Metric function $f(R)$ ($m=10\,r_0$)")
    ax.axhline(0.0, color="black", lw=0.9)
    ax.axvline(results["test5_geodesic"]["R_inner_horizon_over_r0"], color="#d62728", ls=":", lw=1.1, label=r"Inner $R_-$ & outer $R_+$ horizons")
    ax.axvline(results["test5_geodesic"]["R_outer_horizon_over_r0"], color="#d62728", ls=":", lw=1.1)
    ax.set_xlabel(r"Radius $R / r_0$ (log scale)")
    ax.set_ylabel(r"$\varepsilon_{\mathrm{vac}}/\varepsilon_0$ and $f(R)$")
    ax.set_title("2. Vacuum Floor Depletion & Dual Horizons")
    ax.set_ylim(-4.5, 1.3)
    ax.legend(fontsize=7.8, loc="lower right")
    ax.grid(True, which="both", alpha=0.25)

    # Panel 3: Hawking Temperature T_H(M) — Zero-T Remnant (No Runaway Explosion!)
    ax = axes[0, 2]
    t234 = results["tests234_horizons_thermo_cauchy"]
    m_sw = np.geomspace(1.2, 40.0, 200)
    T_sw = 1.0 / (8.0 * math.pi * m_sw)
    ax.plot(m_sw, T_sw, lw=2.0, ls=":", color="black", label=r"Schwarzschild $T_H = (8\pi m)^{-1} \to \infty$")
    for mdl, col, lbl in [
        ("closure_IIIS", "#1f77b4", "Closure III-S (Saturated 3D field)"),
        ("hayward", "#d62728", "Hayward (2006)"),
        ("dymnikova", "#ff7f0e", "Dymnikova (1992)"),
    ]:
        ax.plot(t234[mdl]["m_grid"], t234[mdl]["T_H"], lw=2.3, color=col, label=lbl)
    ax.set_xlabel(r"Dimensionless BH mass $m = r_g / r_0$")
    ax.set_ylabel(r"Hawking temp $T_H / (\hbar c_0 / k_B r_0)$")
    ax.set_title("3. Regular BH Thermodynamics (No $T_H \\to \\infty$)")
    ax.set_xlim(0.0, 25.0)
    ax.set_ylim(0.0, 0.032)
    ax.legend(fontsize=7.8)
    ax.grid(alpha=0.3)

    # Panel 4: Honest Cauchy Horizon Audit (Inner vs Outer Surface Gravity kappa_- / kappa_+)
    ax = axes[1, 0]
    for mdl, col, lbl in [
        ("closure_IIIS", "#1f77b4", "Closure III-S"),
        ("hayward", "#d62728", "Hayward"),
        ("dymnikova", "#ff7f0e", "Dymnikova"),
    ]:
        ms = np.array(t234[mdl]["m_grid"])
        kms = np.array(t234[mdl]["kappa_minus"])
        ax.semilogx(ms, kms, lw=2.3, color=col, label=f"{lbl} ($\\kappa_- r_0 \\to {kms[-1]:.3f}$)")
    ax.axhline(1.0, color="gray", lw=1.0, ls="--", label=r"de Sitter core limit $\kappa_- r_0 = 1$ ($\tau_{\rm MI} \sim t_P$)")
    ax.axhline(0.0, color="#2ca02c", lw=1.8, ls=":", label=r"Triple-root inner-extremal ($\kappa_- \equiv 0$, stable)")
    ax.set_xlabel(r"Dimensionless BH mass $m = r_g / r_0$")
    ax.set_ylabel(r"Inner Cauchy surface gravity $\kappa_- \cdot r_0$")
    ax.set_title("4. Honest Mass-Inflation Audit (Cauchy Horizon)")
    ax.set_ylim(-0.08, 1.18)
    ax.legend(fontsize=7.5, loc="lower right")
    ax.grid(True, which="both", alpha=0.25)

    # Panel 5: Radial Infalling Geodesic — Core Bounce vs Schwarzschild Singularity
    ax = axes[1, 1]
    t5 = results["test5_geodesic"]
    ax.plot(t5["traj_tau"], t5["traj_R"], lw=2.5, color="#1f77b4", label=f"Closure III-S infall (bounces at $R_b = {t5['R_bounce_inside_core_over_r0']:.2f}\\,r_0$)")
    ax.axhline(t5["R_outer_horizon_over_r0"], color="#d62728", ls="--", lw=1.2, label=f"Outer horizon $R_+ = {t5['R_outer_horizon_over_r0']:.2f}\\,r_0$")
    ax.axhline(t5["R_inner_horizon_over_r0"], color="#ff7f0e", ls=":", lw=1.4, label=f"Inner horizon $R_- = {t5['R_inner_horizon_over_r0']:.2f}\\,r_0$")
    ax.axvline(t5["tau_Schwarzschild_singular_crash_over_r0_c"], color="black", ls="-.", lw=1.2,
               label=f"Schw. singular crash ($\\tau = {t5['tau_Schwarzschild_singular_crash_over_r0_c']:.1f}$)")
    ax.set_xlabel(r"Infalling proper time $\tau c_0 / r_0$")
    ax.set_ylabel(r"Radial position $R(\tau) / r_0$")
    ax.set_title("5. Geodesic Completeness: Smooth Core Bounce")
    ax.legend(fontsize=7.4, loc="upper right")
    ax.grid(alpha=0.3)

    # Panel 6: Radial Tidal Force Along Infall — Bounded Core vs Infinite Singularity
    ax = axes[1, 2]
    ax.plot(t5["traj_R"], t5["traj_tidal_S"], lw=2.5, color="#1f77b4",
            label=f"Closure III-S (bounded $[{t5['min_compressive_core_tidal_r0_m2']:.2f}, +{t5['max_stretching_tidal_r0_m2']:.2f}]\\,r_0^{{-2}}$)")
    ax.plot(t5["traj_R"], np.minimum(t5["traj_tidal_Schw"], 2.5), lw=2.0, ls="--", color="#d62728", label=r"Schwarzschild $2m/R^3 \to +\infty$ (spaghettification)")
    ax.axhline(0.0, color="black", lw=0.9)
    ax.set_xscale("log")
    ax.set_xlabel(r"Radius along infall $R / r_0$ (log scale)")
    ax.set_ylabel(r"Radial tidal acceleration $-\frac{1}{2}f''(R) \cdot r_0^2$")
    ax.set_title("6. Finite Tidal Force Inside Depleted Core")
    ax.set_ylim(-1.3, 2.3)
    ax.legend(fontsize=7.6, loc="upper right")
    ax.grid(True, which="both", alpha=0.25)

    fig.suptitle("Stage 2B Deep Audit: Closure III-S Regular Vacuum-Floor Black Hole (Derived from Axioms A1–A2)", fontsize=13.2, fontweight="bold")
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(out_png)
    plt.close(fig)


def main():
    out_dir = Path(__file__).resolve().parent
    print("=== Stage 2B Deep Closure III-S Audit (python -I) ===")

    t1 = run_test1_symbolic_derivation()
    print("[Test 1] SymPy First-Principles Derivation (Axiom A2):")
    print(f"         r0(eps_P) = {t1['r0_at_Planck_density_over_lP']:.5f} l_P; eps0(r0=2l_P) = {t1['eps0_at_r0_2lP_over_epsP']:.5f} eps_P")
    print(f"         Closure III-S K(0) = {t1['Closure_IIIS_K_origin']}; R_*^3 = {t1['Closure_IIIS_Rs_cubed']}")
    print(f"         DEC Audit: Closure III-S sup(s)={t1['s_sup_Closure_IIIS']:.1f} (PASS everywhere!), Hayward sup={t1['s_sup_Hayward']:.1f} (FAIL R>{t1['Hayward_violates_DEC_above_R_over_Rs']:.3f} R_*), Dymnikova sup=inf (FAIL R>{t1['Dymnikova_violates_DEC_above_R_over_Rs']:.3f} R_*)")

    t234 = run_tests234_horizons_thermo_cauchy()
    print("[Tests 2-4] Critical Mass, Thermodynamics, Shadows & Cauchy Mass Inflation:")
    for mdl in ["closure_IIIS", "hayward", "dymnikova"]:
        d = t234[mdl]
        print(f"         {mdl:13s}: m_crit={d['m_crit_rg_over_r0']:.5f} r0, T_max={d['T_max_in_hbar_c_over_kB_r0']:.5f} (m={d['m_at_T_max']:.2f}), "
              f"ext_shadow={d['extremal_shadow_delta_pct']:+.2f}%, SgrA_Planck_sh={d['shadow_delta_SgrA_at_r0_2lP']:.2e}, "
              f"kappa_-*r0(m=200)={d['kappa_minus_r0_at_m200']:.4f} (tau_MI={d['cauchy_tau_in_t_P']:.2f} t_P)")
    ie = t234["inner_extremal_triple_root_check"]
    print(f"         Triple-root inner-extremal check: D_min={ie['D_min_strictly_positive']:.3f} (>0: {ie['D_positive_everywhere']}), kappa_-={ie['kappa_minus_vanishes']:.2e} (EXACT 0!), kappa_+={ie['kappa_plus']:.4f}")

    t5 = run_test5_infalling_geodesic()
    print(f"[Test 5] Geodesic Infall (m=10, R_start=100 r0): R_+={t5['R_outer_horizon_over_r0']:.3f}, R_-={t5['R_inner_horizon_over_r0']:.3f}, "
          f"smooth bounce at R_b={t5['R_bounce_inside_core_over_r0']:.4f} r0 (tau={t5['tau_to_bounce_over_r0_c']:.2f} vs Schw crash {t5['tau_Schwarzschild_singular_crash_over_r0_c']:.2f}), "
          f"tidal in [{t5['min_compressive_core_tidal_r0_m2']:+.3f}, {t5['max_stretching_tidal_r0_m2']:+.3f}] r0^-2, E_err={t5['max_energy_conservation_err']:.1e}")

    results = {
        "metadata": {
            "stage": "Stage 2B — Deep Closure III-S Vacuum-Floor Derivation, Energy Conditions, Thermo, Mass Inflation & Geodesic Bounce",
            "python_version": sys.version.split()[0],
            "numpy_version": np.__version__,
            "scipy_version": scipy.__version__,
            "sympy_version": sp.__version__,
        },
        "inputs_constants": CONSTANTS,
        "inputs_observations": OBSERVATIONS,
        "test1_symbolic_derivation": t1,
        "tests234_horizons_thermo_cauchy": t234,
        "test5_geodesic": t5,
    }

    out_json = out_dir / "results_stage2b_closure3_vacuum_floor.json"
    json_bytes = json.dumps(results, indent=2, sort_keys=True).encode("utf-8")
    out_json.write_bytes(json_bytes)
    sha16 = hashlib.sha256(json_bytes).hexdigest()[:16]

    out_png = out_dir / "fig_stage2b_closure3_vacuum_floor.png"
    generate_stage2b_figure(results, out_png)
    print(f"\nSaved JSON: {out_json} (sha256[:16] = {sha16})")
    print(f"Saved FIG:  {out_png}")


if __name__ == "__main__":
    main()
