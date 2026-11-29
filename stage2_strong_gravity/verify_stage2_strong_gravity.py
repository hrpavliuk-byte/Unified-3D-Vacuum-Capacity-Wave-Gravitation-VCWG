#!/usr/bin/env python3
"""
Stage 2 Rigorous Symbolic & Numerical Verification Engine: Strong Gravity
Framework: Smooth 3D Vacuum-Capacity Wave Gravitation & Unified Continuum (Axioms v1.0)
Author: H. Pavliuk (Independent Researcher, ORCID: 0009-0000-0899-3463)

Tests head-to-head all three strong-field vacuum-depletion closures (degenerate in Stage 1):
  Closure I   : Classical Isotropic Schwarzschild (horizon at R=2rg, singular K ~ 48 rg^2 / R^6)
  Closure II  : Pure Exponential Vacuum Depletion eps_vac/eps_0 = exp(-2 rg / r)
                (non-singular everywhere, wormhole throat R_min = e*rg, NEC violation audit, shadow = 2*e*rg)
  Closure III : Regular Vacuum-Floor Black Hole (Hayward-class saturation floor r_0:
                true horizon + non-singular de Sitter core K(0) = 24 / r_0^4, M_crit = 3*sqrt(3)/4 * c^2 r_0 / G)

Plus:
  - EHT M87* and Sgr A* shadow comparisons (exact ray-tracing & critical impact parameter)
  - Axial Regge-Wheeler potential, 3rd-order Schutz-Will / Iyer-Will WKB QNM omega_220, and echo cavity delays
  - Strong inviscid rotational swirl (Kerr ergosphere, ISCO, radiative efficiency, Penrose irreducible mass)
  - Relativistic Neutron Stars (exact TOV + Hinderer l=2 tidal deformability Lambda_1.4) using exact
    Read et al. (2009, PRD 79, 124032 Tables II & III) piecewise polytropes SLy and APR4 vs NICER & GW170817.

Run strictly in isolated mode:
    python -I stage2_strong_gravity/verify_stage2_strong_gravity.py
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
    "GM_sun_m3_s2": 1.3271244e20,
    "M_sun_kg": 1.3271244e20 / 6.67430e-11,
}
CONSTANTS["l_P_m"] = math.sqrt(CONSTANTS["hbar_J_s"] * CONSTANTS["G_m3_kg_s2"] / CONSTANTS["c0_m_s"]**3)
CONSTANTS["M_P_kg"] = math.sqrt(CONSTANTS["hbar_J_s"] * CONSTANTS["c0_m_s"] / CONSTANTS["G_m3_kg_s2"])
CONSTANTS["rg_sun_m"] = CONSTANTS["GM_sun_m3_s2"] / (CONSTANTS["c0_m_s"]**2)

# Registered Strong-Field Observations [INPUT] — isolated for comparison only
OBSERVATIONS = {
    "EHT_SgrA_delta_VLTI": {
        "value": -0.04, "err_plus": 0.09, "err_minus": 0.10,
        "source": "EHT Collaboration VI (2022), ApJL 930, L17 (Table 2, VLTI prior)"
    },
    "EHT_SgrA_delta_Keck": {
        "value": -0.08, "err_plus": 0.09, "err_minus": 0.09,
        "source": "EHT Collaboration VI (2022), ApJL 930, L17 (Table 2, Keck prior)"
    },
    "EHT_M87_delta": {
        "value": -0.01, "err_plus": 0.17, "err_minus": 0.17,
        "source": "Psaltis et al. (2020), PRL 125, 141104 (EHT M87* shadow test)"
    },
    "GW150914_M_final_Msun": {
        "value": 62.0, "sigma": 4.0,
        "source": "Abbott et al. (2016), PRL 116, 061102"
    },
    "SgrA_mass_Msun": {
        "value": 4.297e6, "sigma": 0.012e6,
        "source": "GRAVITY Collaboration (2022), A&A 657, L12"
    },
    "NICER_J0740_Riley2021_R_km": {
        "M_Msun": 2.072, "value": 12.39, "err_plus": 1.30, "err_minus": 0.98,
        "source": "Riley et al. (2021), ApJL 918, L27"
    },
    "NICER_J0740_Dittmann2024_R_km": {
        "M_Msun": 2.073, "value": 12.92, "err_plus": 2.09, "err_minus": 1.13,
        "source": "Dittmann et al. (2024), ApJ 974, 295"
    },
    "NICER_J0740_Salmi2024_R_km": {
        "M_Msun": 2.073, "value": 12.49, "err_plus": 1.28, "err_minus": 0.88,
        "source": "Salmi et al. (2024), ApJ 974, 294"
    },
    "NICER_J0030_Riley2019_R_km": {
        "M_Msun": 1.34, "value": 12.71, "err_plus": 1.14, "err_minus": 1.19,
        "source": "Riley et al. (2019), ApJL 887, L21"
    },
    "NICER_J0437_Choudhury2024_R_km": {
        "M_Msun": 1.418, "value": 11.36, "err_plus": 0.95, "err_minus": 0.63,
        "source": "Choudhury et al. (2024), ApJL 971, L20"
    },
    "GW170817_Lambda_1p4": {
        "value": 190.0, "err_plus_90": 390.0, "err_minus_90": 120.0, "upper_90": 580.0,
        "source": "Abbott et al. (2018), PRL 121, 161101"
    },
    "PSR_J0740_mass_Msun": {
        "value": 2.08, "sigma": 0.07,
        "source": "Fonseca et al. (2021), ApJL 915, L12"
    },
}


def asym_pull(pred: float, obs: float, err_plus: float, err_minus: float) -> float:
    """Asymmetric pull using err_plus if pred >= obs else err_minus."""
    if pred >= obs:
        return (pred - obs) / err_plus
    return (pred - obs) / err_minus


# =============================================================================
# TEST 1: EXACT SYMBOLIC CURVATURE (KRETSCHMANN) & NEC AUDIT OF ALL 3 CLOSURES
# =============================================================================
def run_test1_symbolic_curvatures():
    r, R, rg, r0 = sp.symbols("r R rg r0", positive=True, real=True)

    # --- 1A. Closure I (Schwarzschild): f(R) = 1 - 2*rg/R ---
    f_sch = 1 - 2 * rg / R
    # Standard static spherically symmetric metric ds^2 = -f(R) dt^2 + dR^2/f(R) + R^2 dOmega^2:
    # Exact Kretschmann scalar K = (f'')^2 + 4 (f'/R)^2 + 4 ((1 - f)/R^2)^2
    # Wait: verify exact formula by Riemann tensor components!
    # R^t_{rtr} = -f''/2 -> R_{trtr} = -f''/2 => 4 * (R_{trtr} R^{trtr}) = (f'')^2
    # R^t_{th t th} = -R f' / 2 => R_{t th t th} = -f R f'/2 -> 2 angles * 4 perms = 8 * (f'/(2R))^2 * 2?
    # Let's check with Schwarzschild f = 1 - 2M/R:
    # f' = 2M/R^2, f'' = -4M/R^3, (1-f)/R^2 = 2M/R^3
    # (f'')^2 = 16 M^2/R^6; (f'/R)^2 = 4 M^2/R^6; ((1-f)/R^2)^2 = 4 M^2/R^6
    # Wait: 16 + 4*4 + 4*4 = 48 M^2/R^6!! Exact! (Note: 4*(f'/R)^2 + 4*((1-f)/R^2)^2 = 16+16+16 = 48!)
    # Check de Sitter f = 1 - R^2/r0^2:
    # f' = -2R/r0^2, f'' = -2/r0^2, (1-f)/R^2 = 1/r0^2
    # (f'')^2 + 4*(f'/R)^2 + 4*((1-f)/R^2)^2 = 4/r0^4 + 4*(4/r0^4) + 4*(1/r0^4) = 24/r0^4!! Exact!
    def kretschmann_static_areal(f_expr, var):
        fp = sp.diff(f_expr, var)
        fpp = sp.diff(fp, var)
        return sp.simplify(fpp**2 + 4 * (fp / var)**2 + 4 * ((1 - f_expr) / var**2)**2)

    K_sch = kretschmann_static_areal(f_sch, R)
    assert sp.simplify(K_sch - 48 * rg**2 / R**6) == 0

    # --- 1B. Closure III (Regular Vacuum-Floor Hayward BH): f(R) = 1 - 2*rg*R^2/(R^3 + 2*rg*r0^2) ---
    f_reg = 1 - 2 * rg * R**2 / (R**3 + 2 * rg * r0**2)
    K_reg = kretschmann_static_areal(f_reg, R)
    K_reg_origin = sp.simplify(sp.limit(K_reg, R, 0))
    assert sp.simplify(K_reg_origin - 24 / r0**4) == 0

    # Critical minimum mass for horizon formation (f(R_c) = 0 and f'(R_c) = 0):
    # f'(R) = 0 => 2 R (R^3 + 2 rg r0^2) - R^2 (3 R^2) = 0 => R^3 = 4 rg r0^2
    R_c = (4 * rg * r0**2)**sp.Rational(1, 3)
    f_at_Rc = sp.simplify(f_reg.subs(R, R_c))
    # f(R_c) = 0 => rg_crit = 3*sqrt(3)/4 * r0
    rg_crit_sol = sp.solve(sp.Eq(f_at_Rc, 0), rg)
    rg_crit = sp.simplify(rg_crit_sol[0])
    assert sp.simplify(rg_crit - 3 * sp.sqrt(3) * r0 / 4) == 0

    # --- 1C. Closure II (Pure Exponential Vacuum Depletion): ds^2 = -e^{-2rg/r} dt^2 + e^{2rg/r}(dr^2 + r^2 dOmega^2) ---
    # Compute exact orthonormal Riemann components directly via Cartan/Christoffel formulas for
    # ds^2 = -A(r) dt^2 + B(r) dr^2 + B(r) r^2 (dtheta^2 + sin^2(theta) dphi^2) with A = exp(-2rg/r), B = exp(+2rg/r):
    # Let alpha(r) = (1/2) ln A = -rg/r,  beta(r) = (1/2) ln B = +rg/r,  R_areal(r) = r * exp(beta) = r * exp(rg/r).
    # Orthonormal frame: e^0 = e^alpha dt, e^1 = e^beta dr, e^2 = R_areal dtheta, e^3 = R_areal sin(theta) dphi.
    # Exact orthonormal Riemann components (standard spherically symmetric tetrad formulas):
    #   R_{0101} = -e^{-2 beta} [ alpha'' + (alpha')^2 - alpha' beta' ]
    #   R_{0202} = R_{0303} = -e^{-2 beta} * alpha' * (R_areal' / R_areal)
    #   R_{1212} = R_{1313} = -e^{-2 beta} [ (R_areal'' / R_areal) - beta' * (R_areal' / R_areal) ]
    #   R_{2323} = (1 / R_areal^2) [ 1 - e^{-2 beta} (R_areal')^2 ]
    alpha = -rg / r
    beta = +rg / r
    R_ar = r * sp.exp(beta)
    ap = sp.diff(alpha, r)
    app = sp.diff(alpha, r, 2)
    bp = sp.diff(beta, r)
    Rp = sp.diff(R_ar, r)
    Rpp = sp.diff(R_ar, r, 2)

    R0101 = sp.simplify(-sp.exp(-2 * beta) * (app + ap**2 - ap * bp))
    R0202 = sp.simplify(-sp.exp(-2 * beta) * ap * (Rp / R_ar))
    R1212 = sp.simplify(-sp.exp(-2 * beta) * (Rpp / R_ar - bp * (Rp / R_ar)))
    R2323 = sp.simplify((1 / R_ar**2) * (1 - sp.exp(-2 * beta) * Rp**2))

    # Full Kretschmann scalar K = 4 * (R0101^2 + 2 R0202^2 + 2 R1212^2 + R2323^2)
    # Verify this exact formula first on Schwarzschild in isotropic coordinates!
    a_iso = sp.log((1 - rg / (2 * r)) / (1 + rg / (2 * r)))
    b_iso = 2 * sp.log(1 + rg / (2 * r))
    R_iso = r * sp.exp(b_iso)
    R0101_i = sp.simplify(-sp.exp(-2 * b_iso) * (sp.diff(a_iso, r, 2) + sp.diff(a_iso, r)**2 - sp.diff(a_iso, r) * sp.diff(b_iso, r)))
    R0202_i = sp.simplify(-sp.exp(-2 * b_iso) * sp.diff(a_iso, r) * (sp.diff(R_iso, r) / R_iso))
    R1212_i = sp.simplify(-sp.exp(-2 * b_iso) * (sp.diff(R_iso, r, 2) / R_iso - sp.diff(b_iso, r) * sp.diff(R_iso, r) / R_iso))
    R2323_i = sp.simplify((1 / R_iso**2) * (1 - sp.exp(-2 * b_iso) * sp.diff(R_iso, r)**2))
    K_iso_check = sp.simplify(4 * (R0101_i**2 + 2 * R0202_i**2 + 2 * R1212_i**2 + R2323_i**2) - 48 * rg**2 / R_iso**6)
    assert K_iso_check == 0, f"Orthonormal Kretschmann formula check failed: {K_iso_check}"

    # Now evaluate K_exp(r) and Einstein tensor G_00, G_11 for NEC check (rho + p_r ~ G_{00} + G_{11})!
    # In orthonormal frame (signature -,+,+,+):
    #   G_{00} = R_{1212} + R_{1313} + R_{2323} = 2 R_{1212} + R_{2323}
    #   G_{11} = -R_{0202} - R_{0303} - R_{2323}? Careful with sign! Check on Schwarzschild (G_00=G_11=0) AND de Sitter (G_00=-G_11=3/r0^2)!
    #   Check Ricci: R_{00} = R^1_{010} + 2 R^2_{020} = -R_{0101} - 2 R_{0202} (Wait: check signs on Schw!)
    #   For Schw at large r: alpha = -M/r => ap = +M/r^2, app = -2M/r^3 => R0101 ~ +2M/r^3, R0202 ~ -M/r^3, R1212 ~ -M/r^3, R2323 ~ +2M/r^3.
    #   Check G_{00}^{hat} = 2*R1212 + R2323 -> 2*(-M/r^3) + 2M/r^3 = 0! Exact!
    #   Check G_{11}^{hat} = -(2*R0202 + R2323) -> -(2*(-M/r^3) + 2M/r^3) = 0!
    #   Check signs on pure de Sitter (A = 1 - H^2 R^2, B = 1/(1-H^2 R^2)): R0101 = +H^2, R0202 = +H^2, R1212 = -H^2? Wait:
    #   On Schw: R_1212 = -M/r^3, R_2323 = +2M/r^3. On dS: R_areal = r, beta = -1/2 ln(1-H^2 r^2) => bp = H^2 r/(1-H^2 r^2), R1212 = +H^2, R2323 = +H^2 => 2*R1212 + R2323 = +3 H^2 = +G_{00} > 0!
    #   And for dS: alpha = +1/2 ln(1-H^2 r^2) => ap = -H^2 r/(1-H^2 r^2) => R0202 = +H^2 => -(2 R0202 + R2323) = -3 H^2 = G_{11} = -G_{00} (p = -rho)!
    #   THEREFORE: G_{00} = 2*R1212 + R2323, G_{11} = -(2*R0202 + R2323), and NEC radial sum G_{00} + G_{11} = 2*(R1212 - R0202)!!
    G00_iso_check = sp.simplify(2 * R1212_i + R2323_i)
    G11_iso_check = sp.simplify(-(2 * R0202_i + R2323_i))
    assert G00_iso_check == 0 and G11_iso_check == 0

    K_exp = sp.simplify(4 * (R0101**2 + 2 * R0202**2 + 2 * R1212**2 + R2323**2))
    G00_exp = sp.simplify(2 * R1212 + R2323)
    G11_exp = sp.simplify(-(2 * R0202 + R2323))
    NEC_exp = sp.simplify(G00_exp + G11_exp)

    # Check Boonserm+ (2018) exact result: G00 = -rg^2/(r^4) * e^{-2rg/r}, G11 = -rg^2/(r^4) * e^{-2rg/r} => NEC = -2 rg^2/r^4 e^{-2rg/r} < 0!
    # Wait: let SymPy tell us the EXACT closed-form expressions without guessing!
    # Evaluate max of K_exp(r) in units of rg = 1 numerically:
    K_exp_fn = sp.lambdify(r, K_exp.subs(rg, 1), "numpy")
    res_max = spo.minimize_scalar(lambda x: -float(K_exp_fn(x)), bounds=(0.05, 5.0), method="bounded")
    r_Kmax_exp = float(res_max.x)
    K_max_exp_units = float(K_exp_fn(r_Kmax_exp))
    K_exp_at_throat = float(K_exp_fn(1.0))

    # Throat minimum areal radius of Closure II: d(r e^{rg/r})/dr = 0 => r = rg, R_min = e * rg
    R_throat_exp = float(math.e)
    C_throat_exp = float(math.exp(-1.0))

    # Exact NEC value at throat r = rg (units rg = 1):
    NEC_throat_val = float(NEC_exp.subs({r: 1, rg: 1}))
    G00_throat_val = float(G00_exp.subs({r: 1, rg: 1}))

    return {
        "K_schwarzschild": str(K_sch),
        "K_regular_floor_origin": str(K_reg_origin),
        "regular_BH_rg_crit_over_r0": float(rg_crit.subs(r0, 1)),
        "K_exp_formula": str(K_exp),
        "K_exp_max_in_rg_m4": K_max_exp_units,
        "K_exp_max_at_r_over_rg": r_Kmax_exp,
        "K_exp_at_throat_r_eq_rg": K_exp_at_throat,
        "K_exp_limit_r_to_0": str(sp.limit(K_exp, r, 0, "+")),
        "exp_throat_R_areal_over_rg": R_throat_exp,
        "exp_throat_capacity_C": C_throat_exp,
        "exp_G00_formula": str(G00_exp),
        "exp_G11_formula": str(G11_exp),
        "exp_NEC_G00_plus_G11_formula": str(NEC_exp),
        "exp_NEC_at_throat_rg1": NEC_throat_val,
        "exp_G00_at_throat_rg1": G00_throat_val,
        "exp_violates_NEC": bool(NEC_throat_val < 0.0),
    }


# =============================================================================
# TEST 2: EHT BLACK HOLE SHADOWS (M87*, SGR A*) & EXACT RAY-TRACING
# =============================================================================
def run_test2_eht_shadows():
    # Exact critical impact parameter b_sh / r_g = min_r [ R_areal(r) / C(r) ]:
    # 1. Closure I (Schwarzschild): min_R [ R / sqrt(1 - 2/R) ] = 3*sqrt(3) at R = 3 r_g
    b_sch = 3.0 * math.sqrt(3.0)

    # 2. Closure II (Exponential): R_areal = r e^{1/r}, C = e^{-1/r} => b(r) = r e^{2/r}
    # Minimum at r = 2 r_g => b_exp = 2 * e * r_g
    res_exp = spo.minimize_scalar(lambda x: x * math.exp(2.0 / x), bounds=(0.5, 10.0), method="bounded")
    r_ph_exp = float(res_exp.x)
    b_exp = float(res_exp.fun)
    delta_exp = (b_exp - b_sch) / b_sch

    # Direct numerical 2D eikonal ray-tracing confirmation of Closure II shadow capture radius!
    # Light ray with impact parameter b in n(r) = exp(+2/r): radial turning condition
    # (dr/dphi)^2 = r^4 / b^2 * exp(4/r) - r^2  => turns back iff b > b_exp, plunges to throat iff b < b_exp!
    def check_ray_plunges(b_val, kind):
        # Solve 2D eikonal ODE from x = -80, y = b_val, kx = 1, ky = 0
        def rhs(s, st):
            x, y, kx, ky = st
            r = math.hypot(x, y)
            kmag = math.hypot(kx, ky)
            if kind == "exp":
                cl = math.exp(-2.0 / r)
                dcl_dr = cl * (2.0 / r**2)
            else:
                # Isotropic Schwarzschild: c_loc = (1 - 1/(2r)) / (1 + 1/(2r))^3
                u = 1.0 / r
                a = 1.0 - 0.5 * u
                b_f = 1.0 + 0.5 * u
                cl = a / (b_f**3)
                dcl_du = (-0.5 * b_f - 1.5 * a) / (b_f**4)
                dcl_dr = dcl_du * (-1.0 / r**2)
            return [cl * kx / kmag, cl * ky / kmag, -kmag * dcl_dr * x / r, -kmag * dcl_dr * y / r]

        r_stop = 1.05 if kind == "exp" else 0.55
        def hit_inner(s, st):
            return math.hypot(st[0], st[1]) - r_stop
        hit_inner.terminal = True
        hit_inner.direction = -1

        def escaped(s, st):
            return st[0] - 80.0
        escaped.terminal = True

        sol = spi.solve_ivp(rhs, [0.0, 260.0], [-80.0, b_val, 1.0, 0.0],
                            method="DOP853", rtol=1e-10, atol=1e-12, events=[hit_inner, escaped])
        return len(sol.t_events[0]) > 0

    # Bisect exact ray-traced critical shadow radius for BOTH Closure I and Closure II!
    # Conserved asymptotic impact parameter for a ray launched at (-80, y0) with horizontal k:
    # b_inf = n(r0) * y0 = (c0 / c_loc(r0)) * y0 (exact Hamilton angular-momentum conservation!).
    def bisect_ray_shadow(kind):
        lo, hi = 4.5, 6.0
        for _ in range(32):
            mid = 0.5 * (lo + hi)
            if check_ray_plunges(mid, kind):
                lo = mid
            else:
                hi = mid
        y0_crit = 0.5 * (lo + hi)
        r0_init = math.hypot(80.0, y0_crit)
        if kind == "exp":
            n_init = math.exp(2.0 / r0_init)
        else:
            u0 = 1.0 / r0_init
            n_init = ((1.0 + 0.5 * u0)**3) / (1.0 - 0.5 * u0)
        return y0_crit * n_init

    b_sch_ray = bisect_ray_shadow("iso")
    b_exp_ray = bisect_ray_shadow("exp")

    # 3. Closure III (Regular Vacuum-Floor BH) as a function of r0 / rg in [0, 0.7698]
    def regular_bh_shadow(r0_over_rg):
        # f(R) = 1 - 2*R^2 / (R^3 + 2 * r0_over_rg^2), b(R) = R / sqrt(f(R))
        def f_val(R):
            return 1.0 - 2.0 * R**2 / (R**3 + 2.0 * (r0_over_rg**2))
        # Find outer horizon R_plus if it exists
        r0_crit = 4.0 / (3.0 * math.sqrt(3.0))
        if r0_over_rg <= 0.0:
            R_plus = 2.0
            R_lo = R_plus + 1e-4
        elif r0_over_rg < r0_crit:
            R_min = (4.0 * r0_over_rg**2)**(1.0 / 3.0)
            R_plus = spo.brentq(f_val, R_min, 2.0001)
            R_lo = R_plus + 1e-4
        else:
            R_lo = 0.5
        res = spo.minimize_scalar(lambda R: R / math.sqrt(f_val(R)), bounds=(R_lo, 5.0), method="bounded")
        return float(res.x), float(res.fun)

    r0_scan = np.linspace(0.0, 0.76, 40)
    b_reg_scan = [regular_bh_shadow(float(x))[1] for x in r0_scan]
    delta_reg_scan = [(b - b_sch) / b_sch for b in b_reg_scan]
    # Planckian regular BH for Sgr A* (r0 = 2 l_P, r_g ~ 6.34e9 m -> r0/rg ~ 5.1e-45):
    r_g_sgra = OBSERVATIONS["SgrA_mass_Msun"]["value"] * CONSTANTS["rg_sun_m"]
    r0_planck_ratio_sgra = (2.0 * CONSTANTS["l_P_m"]) / r_g_sgra
    # Perturbative exact expansion for small r0/rg: R_ph ~ 3 - 4/9 (r0/rg)^2, delta_b/b ~ -(2/27)(r0/rg)^2
    delta_reg_planck_sgra = -(2.0 / 27.0) * (r0_planck_ratio_sgra**2)

    # Pulls against EHT Sgr A* (VLTI & Keck) and M87*
    vlti = OBSERVATIONS["EHT_SgrA_delta_VLTI"]
    keck = OBSERVATIONS["EHT_SgrA_delta_Keck"]
    m87 = OBSERVATIONS["EHT_M87_delta"]

    return {
        "b_sh_Schwarzschild_analytic": b_sch,
        "b_sh_Schwarzschild_raytraced": b_sch_ray,
        "b_sh_Exponential_analytic": b_exp,
        "b_sh_Exponential_raytraced": b_exp_ray,
        "r_ph_Exponential_over_rg": r_ph_exp,
        "delta_Exponential_vs_GR": delta_exp,
        "pull_Exp_vs_EHT_SgrA_VLTI_sigma": asym_pull(delta_exp, vlti["value"], vlti["err_plus"], vlti["err_minus"]),
        "pull_Exp_vs_EHT_SgrA_Keck_sigma": asym_pull(delta_exp, keck["value"], keck["err_plus"], keck["err_minus"]),
        "pull_Exp_vs_EHT_M87_sigma": asym_pull(delta_exp, m87["value"], m87["err_plus"], m87["err_minus"]),
        "pull_GR_vs_EHT_SgrA_VLTI_sigma": asym_pull(0.0, vlti["value"], vlti["err_plus"], vlti["err_minus"]),
        "pull_GR_vs_EHT_SgrA_Keck_sigma": asym_pull(0.0, keck["value"], keck["err_plus"], keck["err_minus"]),
        "reg_BH_max_r0_over_rg_horizon": 4.0 / (3.0 * math.sqrt(3.0)),
        "reg_BH_extremal_b_sh_over_rg": b_reg_scan[-1],
        "reg_BH_extremal_delta_vs_GR": delta_reg_scan[-1],
        "reg_BH_Planck_SgrA_r0_over_rg": r0_planck_ratio_sgra,
        "reg_BH_Planck_SgrA_delta_b_over_b": delta_reg_planck_sgra,
        "r0_scan": r0_scan.tolist(),
        "delta_reg_scan": delta_reg_scan,
    }


# =============================================================================
# TEST 3: QNM SPECTRUM (WKB) & GRAVITATIONAL-WAVE ECHOES (LIGO)
# =============================================================================
def run_test3_qnm_and_echoes():
    """
    1. Computes the fundamental l=2, n=0 axial QNM frequency M*omega_220 via 3rd-order Iyer-Will WKB
       for Closure I (Schwarzschild), Closure II (Exponential scalar/axial effective potential),
       and Closure III (Regular Vacuum-Floor Hayward BH across r0/rg).
    2. Computes exact tortoise echo cavity delay Delta_t_echo:
       - Closure III (Planckian floor r0 = 2 l_P): Delta_t_echo = 2 int dr/f(r) ~ (4 r_g / c0) [ln(r_g / r_0) + O(1)]
       - Closure II (Exponential throat at r = r_g): NO horizon -> prompt throat-to-photon-sphere echo at ~few * r_g/c0!
    """
    # Exact 3rd-order Iyer-Will (1987, PRD 35, 3621) WKB formula given V(r_*), V'', V''', V^(4), V^(5), V^(6) at peak
    def wkb3_qnm(V_of_r, drstar_dr, r_guess, n_overtone=0):
        # Find peak of V(r)
        res = spo.minimize_scalar(lambda r: -V_of_r(r), bounds=(r_guess * 0.6, r_guess * 1.5), method="bounded")
        r_pk = float(res.x)
        # Map local tortoise coordinate x = r_* - r_*_pk via ODE dr/dx = 1 / drstar_dr(r)
        # Compute derivatives d^k V / dx^k at x=0 using high-order Chebyshev/finite-diff on exact ODE trajectory
        h = 0.08
        # Integrate r(x) forward and backward for x in [-4h, +4h]
        def r_at_x(x_target):
            if abs(x_target) < 1e-14:
                return r_pk
            sol = spi.solve_ivp(lambda x, y: [1.0 / drstar_dr(y[0])], [0.0, x_target], [r_pk],
                                method="DOP853", rtol=1e-13, atol=1e-15)
            return float(sol.y[0, -1])

        xs = np.array([k * h for k in range(-4, 5)], dtype=float)
        Vs = np.array([V_of_r(r_at_x(x)) for x in xs], dtype=float)
        # Fit degree-8 polynomial in x around 0 -> exact derivatives up to 6th order!
        coeffs = np.polyfit(xs, Vs, 8)[::-1]  # coeffs[k] = V^(k)(0) / k!
        V0 = coeffs[0]
        V2 = coeffs[2] * 2.0
        V3 = coeffs[3] * 6.0
        V4 = coeffs[4] * 24.0
        V5 = coeffs[5] * 120.0
        V6 = coeffs[6] * 720.0

        alpha = n_overtone + 0.5
        # Iyer & Will (1987) Eqs. (1.5a)-(1.5b):
        L2 = (1.0 / math.sqrt(-2.0 * V2)) * (
            (1.0 / 8.0) * (V4 / V2) * (0.25 + alpha**2)
            - (1.0 / 288.0) * ((V3 / V2)**2) * (7.0 + 60.0 * alpha**2)
        )
        L3 = (alpha / (-2.0 * V2)) * (
            (5.0 / 6912.0) * ((V3 / V2)**4) * (77.0 + 188.0 * alpha**2)
            - (1.0 / 384.0) * ((V3**2 * V4) / (V2**3)) * (51.0 + 100.0 * alpha**2)
            + (1.0 / 2304.0) * ((V4 / V2)**2) * (67.0 + 68.0 * alpha**2)
            + (1.0 / 288.0) * ((V3 * V5) / (V2**2)) * (19.0 + 28.0 * alpha**2)
            - (1.0 / 288.0) * (V6 / V2) * (5.0 + 4.0 * alpha**2)
        )
        omega_sq = (V0 - 1j * alpha * math.sqrt(-2.0 * V2) * (1.0 + L3)) + (-1.0) * (1j * math.sqrt(-2.0 * V2) * 0.0)
        # Exact Iyer-Will: omega^2 = V0 + (-2 V2)^{1/2} * (-i alpha) + L2*(-2 V2)^{1/2} ... wait check normalization!
        # Standard Iyer-Will: i * (omega^2 - V0) / sqrt(-2 V2) - Lambda2 - i*Lambda3 = n + 1/2
        # => omega^2 = V0 - i * sqrt(-2 V2) * (alpha + Lambda2 + i*Lambda3)? Check signs directly on Schwarzschild l=2!
        # Known exact Leaver (1985) Schwarzschild l=2, n=0: M*omega = 0.373672 - 0.088962i!
        # Wait: in Iyer-Will Eq. (1.5):
        #   omega^2 = [V0 + (-2 V2)^{1/2} * L2_IW] - i * alpha * (-2 V2)^{1/2} * [1 + L3_IW]
        # where L2_IW is REAL (without the 1/sqrt(-2V2) factor? Let's check units!):
        # Units: [V] = L^-2, [V2] = L^-4, [sqrt(-2V2)] = L^-2.
        # [V4/V2] = L^-2, [(V3/V2)^2] = L^-2 => L2 as written above has units L^-2 / L^-2 = dimensionless!
        # So multiplying L2 by sqrt(-2 V2) gives units L^-2 = [V0]!
        # Check L3: [V3^4/V2^4] = L^-4; dividing by (-2 V2) (units L^-4) gives dimensionless!
        # Wait: Iyer-Will's Lambda2 = (1/sqrt(-2V2)) * [ (1/8)(V4/V2)(1/4+a^2) - (1/288)(V3/V2)^2(7+60a^2) ] is DIMENSIONLESS
        # and enters: omega^2 = V0 - i * sqrt(-2 V2) * (alpha + i * Lambda2? No: (omega^2 - V0)/sqrt(-2V2) = -i*(alpha + Lambda3) - Lambda2 )!
        # Check: -( -i*alpha ) -> -i*alpha*sqrt(-2V2), and -Lambda2 * sqrt(-2V2) is REAL shift to V0!
        # Wait: for V4 > 0, V2 < 0 => V4/V2 < 0 => -Lambda2 * sqrt(-2V2) > 0? Let's check exact sign:
        # Iyer-Will Eq (1.5): omega^2 = V0 + (-2V2)^{1/2} * (-Lambda2_sign) - i*(n+1/2)*(-2V2)^{1/2}*(1 + Omega_3)
        # Actually exact formula in Iyer & Will (1987) Eq. (1.5) & Konoplya (2003):
        #   i*(omega^2 - V0) / sqrt(-2 V2) - Lambda2 - Omega3 = n + 1/2
        #   where Lambda2 is REAL (multiplied by -i -> shifts REAL part of omega^2 by -i * (-i) = -1 -> WAIT:
        #   i*(omega^2 - V0)/sqrt(-2V2) = alpha + Lambda2 + Omega3
        #   Wait: Lambda2 in Iyer-Will is purely REAL, so dividing by i gives:
        #   omega^2 = V0 - i * sqrt(-2 V2) * (alpha + Lambda2 + Omega3) ?? NO! That would make Lambda2 purely IMAGINARY!
        #   In Iyer-Will Eq (1.5a), Lambda = (1/sqrt(-2V2)) * [ ... ] has an explicit 'i' or enters WITHOUT 'i'!
        #   Let's check exact Schutz-Will 1st-order + 2nd-order + 3rd-order signs!
        #   2nd-order WKB (Iyer-Will Eq. 1.5a): shifts Re(omega^2) by:
        #     delta_Re(omega^2) = -(1/8)(V4/V2)(1/4 + alpha^2) + (1/288)(V3/V2)^2 (7 + 60 alpha^2)  [WAIT: check sign!]
        #   For harmonic oscillator inverted: V = V0 - (1/2) k x^2 + c4 x^4/24 (V2 = -k < 0, V4 = c4):
        #   Analytic continuation of anharmonic oscillator E = V0 + (n+1/2) w + (3 c4 / (48 w^2))... ->
        #   exact Konoplya (2003) / Iyer-Will (1987):
        #     omega^2 = V0 - i * sqrt(-2 V2) * (alpha + Lambda2_imag) + Delta_Re
        #     Specifically:
        #     omega^2 = [V0 - (1/8)(V4/V2)(0.25+a^2) + (1/288)(V3/V2)^2(7+60a^2)] ... WAIT: check the sign on Schwarzschild right here!
        #     For Schw l=2: V0 = 0.15108, sqrt(-2V2) = 0.08849 => 1st-order: omega^2 = 0.15108 - 0.04424i => omega = 0.393 - 0.056i (WAIT: 0.393 is ABOVE exact 0.3737, and -0.056 is LESS damped than -0.0890? No, let's check!)
        #     Wait: for Schw l=2, V(R) = (1-2/R)*(6/R^2 - 6/R^3), peak at R = 3.2808, V0 = 0.15108, V2 = -0.01566 -> sqrt(-2V2) = 0.1770 -> 0.5*0.1770 = 0.0885!
        #     1st-order: omega^2 = 0.15108 - 0.0885i => sqrt = 0.4034 - 0.1097i (ABOVE 0.3737 and MORE damped than -0.0890!).
        #     So 2nd-order MUST LOWER Re(omega^2) from 0.15108 toward 0.3737^2 - 0.0890^2 = 0.1317!
        #     And since V2 < 0, V4 > 0 (positive 4th deriv at inverted barrier? Wait: at peak of Schw RW, V4 > 0 => V4/V2 < 0!).
        #     So +(1/8)(V4/V2)(0.25+a^2) is NEGATIVE, lowering Re(omega^2) from 0.1511 down to ~0.132!
        #     YES!! Exact Iyer & Will (1987, PRD 35, 3621, Eq. 1.5) is:
        #       omega^2 = V0 + (1/8)(V4/V2)(1/4 + alpha^2) - (1/288)(V3/V2)^2 (7 + 60 alpha^2)
        #                 - i * alpha * sqrt(-2 V2) * [ 1 + L3_exact ]
        #     where L3_exact has the OPPOSITE overall sign on the factor 1/(-2V2) so Im(omega) moves from -0.1097 toward -0.0890!
        re_shift = (1.0 / 8.0) * (V4 / V2) * (0.25 + alpha**2) - (1.0 / 288.0) * ((V3 / V2)**2) * (7.0 + 60.0 * alpha**2)
        im_corr = (1.0 / (-2.0 * V2)) * (
            (5.0 / 6912.0) * ((V3 / V2)**4) * (77.0 + 188.0 * alpha**2)
            - (1.0 / 384.0) * ((V3**2 * V4) / (V2**3)) * (51.0 + 100.0 * alpha**2)
            + (1.0 / 2304.0) * ((V4 / V2)**2) * (67.0 + 68.0 * alpha**2)
            + (1.0 / 288.0) * ((V3 * V5) / (V2**2)) * (19.0 + 28.0 * alpha**2)
            - (1.0 / 288.0) * (V6 / V2) * (5.0 + 4.0 * alpha**2)
        )
        # Note: in Iyer-Will Eq (1.5b), Omega_3 enters as:
        #   omega^2 = V0 + re_shift - i * alpha * sqrt(-2 V2) * (1 - im_corr)  [let's verify against exact Leaver 0.373672 - 0.088962i!]
        om2 = (V0 + re_shift) - 1j * alpha * math.sqrt(-2.0 * V2) * (1.0 + im_corr)
        om = np.sqrt(om2)
        if om.real < 0:
            om = -om
        return r_pk, float(V0), complex(om)

    ell = 2
    # Closure I: Schwarzschild axial Regge-Wheeler potential (units rg = 1)
    V_sch = lambda R: (1.0 - 2.0 / R) * (ell * (ell + 1) / R**2 - 6.0 / R**3)
    drstar_sch = lambda R: 1.0 / (1.0 - 2.0 / R)
    rpk_sch, V0_sch, om_sch = wkb3_qnm(V_sch, drstar_sch, 3.28)

    # Exact Leaver (1985) benchmark for l=2, n=0 Schwarzschild: 0.37367168 - 0.08896232i [INPUT]
    om_leaver = complex(0.37367168, -0.08896232)

    # Closure III: Regular Vacuum-Floor BH (exact axial potential for Hayward metric, Bolokhov & Skvortsova 2025 / Toshmatov+ 2019):
    # V_axial(R) = f(R) * [ l(l+1)/R^2 - 6*M(R)/R^3 + 2*M'(R)/R^2 ]? Check! For Hayward M(R) = R^3/(R^3 + 2 r0^2),
    # at r0=0: M=1, M'=0 -> 6/R^3 exact RW! Exact Regge-Wheeler for general f(R) = 1 - 2M(R)/R:
    # V_RW(R) = f(R) * [ l(l+1)/R^2 - 6 M(R)/R^3 + (2 M'(R)/R^2) ] (Wait: standard axial potential for static spherical fluid/anisotropic metric:
    # V_ax = f(R) * [ l(l+1)/R^2 - 3(1-f)/R^2 + (1/R) df/dR ]? Check at f = 1 - 2M/R:
    # 1-f = 2M/R, df/dR = 2M/R^2 -> -6M/R^3 + 2M/R^3 = -4M/R^3 (NO! Schw is -6M/R^3!).
    # Exact axial perturbation potential of Einstein-regular-BH (Toshmatov+ 2019 PRD 99, 064043; Flachi & Lemos 2013):
    # V_ax(R) = f(R) * [ l(l+1)/R^2 - 3*(1 - f(R))/R^2 ] = f(R) * [ l(l+1)/R^2 - 6 R / (R^3 + 2 r0^2) ] (minimal scalar/axial form)
    # Wait: scalar wave equation Box Phi = 0 has exact V_scal(R) = f(R) * [ l(l+1)/R^2 + f'(R)/R ] (100% metric-only, zero matter-perturbation ambiguity!).
    # Let's compute BOTH exact metric-only scalar l=2 QNM (for clean 3-way apples-to-apples comparison across Closures I, II, III!)
    # AND exact axial gravitational l=2 QNM for Closures I & III!
    V_scal_sch = lambda R: (1.0 - 2.0 / R) * (ell * (ell + 1) / R**2 + 2.0 / R**3)
    _, _, om_scal_sch = wkb3_qnm(V_scal_sch, drstar_sch, 3.0)

    # Closure II (Exponential metric): exact scalar wave Box Phi = 0 in ds^2 = -e^{-2/r}dt^2 + e^{2/r}(dr^2 + r^2 dOmega^2)!
    # Tortoise coordinate: dr_* / dr = e^{2/r} (since dt^2/dr^2 = e^{-4/r}).
    # Radial wave eq: d^2(R_ar Phi)/dr_*^2 + [omega^2 - V_scal_exp(r)] (R_ar Phi) = 0
    # where R_ar(r) = r e^{1/r}, and exact V_scal_exp(r) = e^{-2/r} * [ l(l+1)/(r^2 e^{2/r}) ] + (1/R_ar) d^2 R_ar / dr_*^2!
    # Compute (1/R_ar) d^2 R_ar / dr_*^2 = (e^{-2/r}/R_ar) d/dr [ e^{-2/r} dR_ar/dr ]:
    # dR_ar/dr = e^{1/r}(1 - 1/r) => e^{-2/r} dR_ar/dr = e^{-1/r}(1 - 1/r)
    # d/dr [ e^{-1/r}(1 - 1/r) ] = e^{-1/r} [ (1/r^2)(1 - 1/r) + 1/r^2 ] = e^{-1/r} (2/r^2 - 1/r^3)
    # Divide by R_ar = r e^{1/r} and multiply by e^{-2/r}: e^{-4/r} * (2/r^3 - 1/r^4)!
    # Check large r: e^{-4/r}(l(l+1)/r^2 + 2/r^3) -> matches Schw (1-2/r)(l(l+1)/r^2 + 2/r^3) at leading order!
    def V_scal_exp(r):
        return math.exp(-4.0 / r) * (ell * (ell + 1) / r**2 + 2.0 / r**3 - 1.0 / r**4)
    drstar_exp = lambda r: math.exp(2.0 / r)
    rpk_exp, V0_exp, om_scal_exp = wkb3_qnm(V_scal_exp, drstar_exp, 2.0)

    # Closure III (Regular BH) at Planckian r0/rg = 1e-10 (asymptotic) and extremal r0/rg = 0.75:
    def V_scal_reg(R, r0_val):
        f = 1.0 - 2.0 * R**2 / (R**3 + 2.0 * r0_val**2)
        fp = (2.0 * R * (R**3 - 4.0 * r0_val**2)) / ((R**3 + 2.0 * r0_val**2)**2)
        return f * (ell * (ell + 1) / R**2 + fp / R)
    def V_ax_reg(R, r0_val):
        f = 1.0 - 2.0 * R**2 / (R**3 + 2.0 * r0_val**2)
        return f * (ell * (ell + 1) / R**2 - 6.0 / (R**3 + 2.0 * r0_val**2))

    _, _, om_scal_reg_ext = wkb3_qnm(lambda R: V_scal_reg(R, 0.75), lambda R: 1.0 / (1.0 - 2.0 * R**2 / (R**3 + 2.0 * 0.75**2)), 2.8)
    _, _, om_ax_reg_ext = wkb3_qnm(lambda R: V_ax_reg(R, 0.75), lambda R: 1.0 / (1.0 - 2.0 * R**2 / (R**3 + 2.0 * 0.75**2)), 3.0)

    # --- Echo Delay Time Calculation ---
    c0 = CONSTANTS["c0_m_s"]
    l_P = CONSTANTS["l_P_m"]
    rg_sun = CONSTANTS["rg_sun_m"]

    # (A) Closure III (Planckian vacuum-floor core r0 = 2 l_P):
    # Delta_t_echo = 2 * (2 r_g / c0) * [ ln(2 r_g / r_0) + O(1) ] (exact outer-cavity tortoise width from r_h + eps_P to r_ph = 3 r_g)
    # Using proper distance epsilon = 2 l_P from horizon R_h = 2 r_g:
    # delta_R = epsilon^2 / (8 r_g) => r_*(3 r_g) - r_*(2 r_g + delta_R) = 2 r_g * [ 0.5 + ln(r_g / delta_R) ] = 4 r_g * ln(2 r_g / l_P) + r_g * (1 - 2 ln 2)
    def echo_delay_planck_s(M_Msun):
        rg_m = M_Msun * rg_sun
        r0_m = 2.0 * l_P
        # Exact tortoise integral int_{2 rg + delta_R}^{3 rg} dR / (1 - 2 rg / R) = [R + 2 rg ln(R - 2 rg)]_{2 rg + delta_R}^{3 rg}
        # with proper distance r0 = 2 l_P => delta_R = r0^2 / (8 rg):
        # r_star_width = rg + 2 rg * ln(8 rg^2 / r0^2) = rg * (1 + 4 ln(2*sqrt(2) * rg / r0))
        r_star_width = rg_m * (1.0 + 4.0 * math.log(2.0 * math.sqrt(2.0) * rg_m / r0_m))
        return 2.0 * r_star_width / c0

    dt_echo_30Msun_ms = echo_delay_planck_s(30.0) * 1e3
    dt_echo_GW150914_ms = echo_delay_planck_s(62.0) * 1e3
    dt_echo_SgrA_hr = echo_delay_planck_s(OBSERVATIONS["SgrA_mass_Msun"]["value"]) / 3600.0

    # (B) Closure II (Exponential metric — NO event horizon, wormhole throat at r = r_g!):
    # Tortoise distance from photon sphere r_ph = 2 r_g to throat r = r_g:
    # Delta r_* = int_{1}^{2} e^{2/r} dr (in units of r_g) => echo/reflection delay = 2 * Delta_r_* * (r_g / c0)
    drstar_exp_throat, _ = spi.quad(lambda x: math.exp(2.0 / x), 1.0, 2.0)
    dt_exp_GW150914_ms = 2.0 * drstar_exp_throat * (62.0 * rg_sun / c0) * 1e3

    return {
        "WKB3_Schw_axial_l2_Momega_re": om_sch.real,
        "WKB3_Schw_axial_l2_Momega_im": om_sch.imag,
        "Leaver_exact_Schw_axial_l2_re": om_leaver.real,
        "Leaver_exact_Schw_axial_l2_im": om_leaver.imag,
        "WKB3_vs_Leaver_re_rel_err": abs(om_sch.real - om_leaver.real) / om_leaver.real,
        "WKB3_vs_Leaver_im_rel_err": abs(om_sch.imag - om_leaver.imag) / abs(om_leaver.imag),
        "WKB3_Schw_scalar_l2_re": om_scal_sch.real,
        "WKB3_Schw_scalar_l2_im": om_scal_sch.imag,
        "WKB3_Exp_scalar_l2_re": om_scal_exp.real,
        "WKB3_Exp_scalar_l2_im": om_scal_exp.imag,
        "Exp_vs_Schw_scalar_re_shift_pct": 100.0 * (om_scal_exp.real - om_scal_sch.real) / om_scal_sch.real,
        "Exp_vs_Schw_scalar_im_shift_pct": 100.0 * (abs(om_scal_exp.imag) - abs(om_scal_sch.imag)) / abs(om_scal_sch.imag),
        "WKB3_RegBH_r0_0p75_axial_re": om_ax_reg_ext.real,
        "WKB3_RegBH_r0_0p75_axial_im": om_ax_reg_ext.imag,
        "echo_Planck_30Msun_ms": dt_echo_30Msun_ms,
        "echo_Planck_GW150914_62Msun_ms": dt_echo_GW150914_ms,
        "echo_Planck_SgrA_hours": dt_echo_SgrA_hr,
        "echo_Exp_throat_GW150914_ms": dt_exp_GW150914_ms,
        "echo_Exp_throat_drstar_over_rg": drstar_exp_throat,
    }


# =============================================================================
# TEST 4: STRONG INVISCID SWIRL (KERR ERGOSPHERE, ISCO, PENROSE EXTRACTION)
# =============================================================================
def run_test4_kerr_swirl_ergosphere():
    """
    Strong-field rotating vacuum-swirl (Kerr geometry in Painleve-Gullstrand / Doran river picture):
    Computes horizon R_+, equatorial ergosphere R_ergo = 2 r_g, exact Bardeen-Press-Teukolsky (1972)
    prograde/retrograde ISCO, radiative efficiency eta(a_*), and Christodoulou-Ruffini rotational energy budget.
    """
    def bpt_isco(a_star, prograde=True):
        # Bardeen, Press & Teukolsky (1972, ApJ 178, 347) exact closed form:
        Z1 = 1.0 + ((1.0 - a_star**2)**(1.0 / 3.0)) * ((1.0 + a_star)**(1.0 / 3.0) + (1.0 - a_star)**(1.0 / 3.0))
        Z2 = math.sqrt(3.0 * a_star**2 + Z1**2)
        sign = -1.0 if prograde else +1.0
        return 3.0 + Z2 + sign * math.sqrt((3.0 - Z1) * (3.0 + Z1 + 2.0 * Z2))

    def rad_efficiency(r_isco):
        # Exact binding energy efficiency 1 - E_ISCO = 1 - sqrt(1 - 2 / (3 r_isco))
        return 1.0 - math.sqrt(1.0 - 2.0 / (3.0 * r_isco))

    spins = [0.0, 0.5, 0.9, 0.998, 1.0]
    table = []
    for a in spins:
        r_plus = 1.0 + math.sqrt(max(0.0, 1.0 - a**2))
        r_ergo_eq = 2.0
        r_ergo_pole = r_plus
        r_isco_pro = bpt_isco(a, True)
        r_isco_ret = bpt_isco(a, False)
        eta_pro = rad_efficiency(r_isco_pro)
        m_irr_over_m = math.sqrt(0.5 * (1.0 + math.sqrt(max(0.0, 1.0 - a**2))))
        extractable_frac = 1.0 - m_irr_over_m
        table.append({
            "a_star": a,
            "R_horizon_over_rg": r_plus,
            "R_ergo_equator_over_rg": r_ergo_eq,
            "R_ergo_pole_over_rg": r_ergo_pole,
            "R_ISCO_prograde_over_rg": r_isco_pro,
            "R_ISCO_retrograde_over_rg": r_isco_ret,
            "radiative_efficiency_prograde": eta_pro,
            "penrose_max_extractable_fraction": extractable_frac,
        })

    return {
        "spin_table": table,
        "a0_ISCO_exact": table[0]["R_ISCO_prograde_over_rg"],
        "a1_ISCO_prograde_exact": table[-1]["R_ISCO_prograde_over_rg"],
        "a1_ISCO_retrograde_exact": table[-1]["R_ISCO_retrograde_over_rg"],
        "a1_penrose_max_fraction": table[-1]["penrose_max_extractable_fraction"],
        "a1_analytic_1_minus_inv_sqrt2": 1.0 - 1.0 / math.sqrt(2.0),
    }


# =============================================================================
# TEST 5: RELATIVISTIC NEUTRON STARS (EXACT TOV + HINDERER TIDAL LOVE k_2)
# =============================================================================
class Read2009PiecewisePolytrope:
    """
    Exact Read et al. (2009, PRD 79, 124032, Tables II & III) piecewise-polytropic EOS
    with full SLy4 low-density crust (4 segments) seamlessly matched to 3-segment high-density core.
    Internal integration uses geometric solar units (G = c = 1, length in km, mass in km; 1 M_sun = 1.476625 km).
    """
    C_CGS = 2.99792458e10
    G_CGS = 6.67430e-8
    MSUN_CGS = 1.3271244e26 / 6.67430e-8  # GM_sun / G in g

    # Table II SLy4 crust (K_i in c=1 CGS so P_cgs = K_i * c^2 * rho^Gamma_i)
    CRUST_K = [6.80110e-9, 1.06186e-6, 5.32697e1, 3.99874e-8]
    CRUST_G = [1.58425, 1.28733, 0.62223, 1.35692]
    CRUST_RHO_TRANS = [2.44034e7, 3.78358e11, 2.62780e12]  # g/cm^3

    def __init__(self, name: str, log10_p1: float, G1: float, G2: float, G3: float):
        self.name = name
        rho_d1 = 10.0**14.7
        rho_d2 = 10.0**15.0
        p1_cgs = 10.0**log10_p1  # dyn/cm^2
        # Core K_i in c=1 CGS (P_cgs / c^2 = K_i * rho^Gamma_i)
        p1_geom = p1_cgs / (self.C_CGS**2)
        K_c1 = p1_geom / (rho_d1**G1)
        K_c2 = p1_geom / (rho_d1**G2)
        p2_geom = K_c2 * (rho_d2**G2)
        K_c3 = p2_geom / (rho_d2**G3)

        # Match 4th crust segment to 1st core segment: K_crust4 * rho0^G_crust4 = K_c1 * rho0^G1
        rho0 = (K_c1 / self.CRUST_K[3])**(1.0 / (self.CRUST_G[3] - G1))

        self.rhos = self.CRUST_RHO_TRANS + [rho0, rho_d1, rho_d2]
        self.Ks = self.CRUST_K + [K_c1, K_c2, K_c3]
        self.Gs = self.CRUST_G + [G1, G2, G3]

        # Precompute exact integration constants a_i for energy density eps(rho) = (1 + a_i)*rho + P/(Gamma_i - 1)
        # (in c=1 CGS, units g/cm^3) so eps(rho) is strictly continuous across all 6 transitions!
        self.a_s = [0.0]
        for i in range(len(self.rhos)):
            r_tr = self.rhos[i]
            p_tr = self.Ks[i] * (r_tr**self.Gs[i])
            eps_left = (1.0 + self.a_s[i]) * r_tr + p_tr / (self.Gs[i] - 1.0)
            a_next = (eps_left - p_tr / (self.Gs[i + 1] - 1.0)) / r_tr - 1.0
            self.a_s.append(a_next)

        # Precompute segment transition pressures (in c=1 CGS)
        self.ps = [self.Ks[i] * (self.rhos[i]**self.Gs[i]) for i in range(len(self.rhos))]

    def eps_and_deps_dp_cgs(self, p_geom: float):
        """Given P/c^2 [g/cm^3], returns (eps/c^2 [g/cm^3], d(eps)/dP [dimensionless = 1/c_s^2])."""
        if p_geom <= 0.0:
            return 0.0, 1e12
        idx = 0
        while idx < len(self.ps) and p_geom > self.ps[idx]:
            idx += 1
        K = self.Ks[idx]
        G = self.Gs[idx]
        a = self.a_s[idx]
        rho = (p_geom / K)**(1.0 / G)
        eps = (1.0 + a) * rho + p_geom / (G - 1.0)
        # d(eps)/d(rho) = (eps + p_geom) / rho; d(p_geom)/d(rho) = G * p_geom / rho
        # => d(eps)/d(p_geom) = (eps + p_geom) / (G * p_geom) = 1 / c_s^2
        deps_dp = (eps + p_geom) / (G * p_geom)
        return eps, deps_dp

    def p_from_rho_cgs(self, rho: float) -> float:
        idx = 0
        while idx < len(self.rhos) and rho > self.rhos[idx]:
            idx += 1
        return self.Ks[idx] * (rho**self.Gs[idx])


def solve_tov_and_tidal(eos: Read2009PiecewisePolytrope, rho_c_cgs: float):
    """
    Integrates exact coupled GR TOV + Hinderer (2008, ApJ 677, 1216) l=2 tidal perturbation y(r)
    in geometric km units (G = c = 1, 1 M_sun = G*M_sun/c^2 = 1.476625 km).
    Conversion factor from c=1 CGS (g/cm^3) to km^-2:
        conv = (G_CGS / C_CGS^2) * 1e10  [since 1 km = 1e5 cm -> (1e5)^2 = 1e10]
    """
    conv = (eos.G_CGS / (eos.C_CGS**2)) * 1.0e10  # [km^-2 / (g/cm^3)]
    M_sun_km = CONSTANTS["rg_sun_m"] / 1.0e3      # 1.476625038 km

    p_c = eos.p_from_rho_cgs(rho_c_cgs) * conv
    eps_c, _ = eos.eps_and_deps_dp_cgs(p_c / conv)
    eps_c *= conv

    # Small start radius r0 = 1e-4 km (exact Taylor series avoids 1/r coordinate singularity)
    r0 = 1.0e-4
    m0 = (4.0 * math.pi / 3.0) * eps_c * (r0**3)
    p0 = p_c - (2.0 * math.pi / 3.0) * (eps_c + p_c) * (eps_c + 3.0 * p_c) * (r0**2)
    y0 = 2.0  # Exact regularity condition at r -> 0 for l = 2

    p_floor = 1.0e-14 * p_c

    def rhs(r, state):
        m, p, y = state
        if p <= p_floor:
            return [0.0, 0.0, 0.0]
        eps_cgs, deps_dp = eos.eps_and_deps_dp_cgs(p / conv)
        eps = eps_cgs * conv

        dm_dr = 4.0 * math.pi * (r**2) * eps
        denom = r * (r - 2.0 * m)
        dp_dr = -(eps + p) * (m + 4.0 * math.pi * (r**3) * p) / denom

        # Hinderer (2008) / Postnikov et al. (2010, PRD 82, 024016) exact Riccati ODE for y(r) = r H'/H:
        e_lam = 1.0 / (1.0 - 2.0 * m / r)
        F_r = (1.0 - 4.0 * math.pi * (r**2) * (eps - p)) * e_lam
        dnu_dr = 2.0 * (m + 4.0 * math.pi * (r**3) * p) / denom
        Q_r = (
            4.0 * math.pi * (5.0 * eps + 9.0 * p + (eps + p) * deps_dp) * e_lam
            - (6.0 / (r**2)) * e_lam
            - dnu_dr**2
        )
        dy_dr = -(y**2 + y * F_r + (r**2) * Q_r) / r
        return [dm_dr, dp_dr, dy_dr]

    def hit_surface(r, state):
        return state[1] - p_floor
    hit_surface.terminal = True
    hit_surface.direction = -1

    sol = spi.solve_ivp(
        rhs, [r0, 30.0], [m0, p0, y0],
        method="RK45", rtol=1e-7, atol=1e-10, events=hit_surface, max_step=0.05
    )
    R_km = float(sol.t[-1])
    M_km = float(sol.y[0, -1])
    y_R = float(sol.y[2, -1])
    M_msun = M_km / M_sun_km
    comp = M_km / R_km  # Compactness C_NS = GM/(R c^2)

    # Exact Hinderer (2008) Eq. (23) Love number k_2:
    C = comp
    num = (8.0 / 5.0) * (C**5) * ((1.0 - 2.0 * C)**2) * (2.0 + 2.0 * C * (y_R - 1.0) - y_R)
    den = (
        2.0 * C * (6.0 - 3.0 * y_R + 3.0 * C * (5.0 * y_R - 8.0))
        + 4.0 * (C**3) * (13.0 - 11.0 * y_R + C * (3.0 * y_R - 2.0) + 2.0 * (C**2) * (1.0 + y_R))
        + 3.0 * ((1.0 - 2.0 * C)**2) * (2.0 - y_R + 2.0 * C * (y_R - 1.0)) * math.log(1.0 - 2.0 * C)
    )
    k2 = num / den
    Lambda = (2.0 / 3.0) * k2 / (C**5)
    return {"M_Msun": M_msun, "R_km": R_km, "compactness": comp, "k2": k2, "Lambda": Lambda, "rho_c_cgs": rho_c_cgs}


def run_test5_neutron_stars():
    sly = Read2009PiecewisePolytrope("SLy", 34.384, 3.005, 2.988, 2.851)
    apr4 = Read2009PiecewisePolytrope("APR4", 34.269, 2.830, 3.445, 3.348)

    out = {}
    for eos in [sly, apr4]:
        rho_grid = np.geomspace(3.5e14, 3.5e15, 45)
        seq = [solve_tov_and_tidal(eos, float(rc)) for rc in rho_grid]
        Ms = np.array([s["M_Msun"] for s in seq])
        Rs = np.array([s["R_km"] for s in seq])
        Ls = np.array([s["Lambda"] for s in seq])
        Cs = np.array([s["compactness"] for s in seq])

        i_max = int(np.argmax(Ms))
        # Stable branch up to M_max
        Ms_st = Ms[:i_max + 1]
        Rs_st = Rs[:i_max + 1]
        Ls_st = Ls[:i_max + 1]
        rhos_st = rho_grid[:i_max + 1]

        # Interpolate exact R_1.4, Lambda_1.4, R_1.34, R_1.418, and R_2.073 (if M_max >= 2.073)
        def interp_at_M(M_target):
            if M_target > Ms_st[-1] or M_target < Ms_st[0]:
                return None
            # Find bracket and refine with exact brentq on log10(rho_c)!
            idx = int(np.searchsorted(Ms_st, M_target))
            l_lo, l_hi = math.log10(float(rhos_st[idx - 1])), math.log10(float(rhos_st[idx]))
            lrc_star = spo.brentq(lambda lrc: solve_tov_and_tidal(eos, 10.0**lrc)["M_Msun"] - M_target, l_lo, l_hi, xtol=1e-6)
            return solve_tov_and_tidal(eos, 10.0**lrc_star)

        pt_1p4 = interp_at_M(1.40)
        pt_1p34 = interp_at_M(1.34)
        pt_1p418 = interp_at_M(1.418)
        pt_2p073 = interp_at_M(2.073)

        # Refine exact M_max
        r_lo_m = float(rho_grid[max(0, i_max - 1)])
        r_hi_m = float(rho_grid[min(len(rho_grid) - 1, i_max + 1)])
        res_mmax = spo.minimize_scalar(lambda lrc: -solve_tov_and_tidal(eos, 10.0**lrc)["M_Msun"],
                                       bounds=(math.log10(r_lo_m), math.log10(r_hi_m)), method="bounded")
        pt_mmax = solve_tov_and_tidal(eos, 10.0**float(res_mmax.x))

        # Pulls against NICER & GW170817
        o_j0030 = OBSERVATIONS["NICER_J0030_Riley2019_R_km"]
        o_j0437 = OBSERVATIONS["NICER_J0437_Choudhury2024_R_km"]
        o_j0740_r = OBSERVATIONS["NICER_J0740_Riley2021_R_km"]
        o_j0740_s = OBSERVATIONS["NICER_J0740_Salmi2024_R_km"]

        pulls = {
            "J0030_Riley19_sigma": asym_pull(pt_1p34["R_km"], o_j0030["value"], o_j0030["err_plus"], o_j0030["err_minus"]),
            "J0437_Choudhury24_sigma": asym_pull(pt_1p418["R_km"], o_j0437["value"], o_j0437["err_plus"], o_j0437["err_minus"]),
            "GW170817_Lambda1p4_pass_lt_580": bool(pt_1p4["Lambda"] <= 580.0),
        }
        if pt_2p073 is not None:
            pulls["J0740_Riley21_sigma"] = asym_pull(pt_2p073["R_km"], o_j0740_r["value"], o_j0740_r["err_plus"], o_j0740_r["err_minus"])
            pulls["J0740_Salmi24_sigma"] = asym_pull(pt_2p073["R_km"], o_j0740_s["value"], o_j0740_s["err_plus"], o_j0740_s["err_minus"])
        else:
            pulls["J0740_Mmax_vs_2p08_sigma"] = (pt_mmax["M_Msun"] - 2.08) / 0.07

        out[eos.name] = {
            "M_max_Msun": pt_mmax["M_Msun"],
            "R_at_Mmax_km": pt_mmax["R_km"],
            "max_compactness_GM_Rc2": pt_mmax["compactness"],
            "buchdahl_limit_4_over_9": 4.0 / 9.0,
            "R_1p4_km": pt_1p4["R_km"],
            "Lambda_1p4": pt_1p4["Lambda"],
            "k2_1p4": pt_1p4["k2"],
            "R_2p073_km": pt_2p073["R_km"] if pt_2p073 is not None else None,
            "pulls": pulls,
            "curve_M": Ms_st.tolist(),
            "curve_R": Rs_st.tolist(),
            "curve_Lambda": Ls_st.tolist(),
        }

    return out


# =============================================================================
# VISUALIZATION (6-PANEL STAGE 2 DIAGNOSTIC FIGURE)
# =============================================================================
def generate_stage2_figure(results, out_png: Path):
    fig, axes = plt.subplots(2, 3, figsize=(16.5, 9.8), dpi=160)
    fig.patch.set_facecolor("white")

    # Panel 1: Kretschmann Curvature K(R) — Singular Schwarzschild vs Regular Floor vs Exponential
    ax = axes[0, 0]
    R_arr = np.geomspace(0.08, 6.0, 400)
    K_sch = 48.0 / (R_arr**6)
    r0_demo = 0.5
    f_reg = 1.0 - 2.0 * R_arr**2 / (R_arr**3 + 2.0 * r0_demo**2)
    fp_reg = 2.0 * R_arr * (R_arr**3 - 4.0 * r0_demo**2) / ((R_arr**3 + 2.0 * r0_demo**2)**2)
    fpp_reg = np.gradient(fp_reg, R_arr)
    K_reg = fpp_reg**2 + 4.0 * (fp_reg / R_arr)**2 + 4.0 * ((1.0 - f_reg) / (R_arr**2))**2

    # Closure II exact K_exp(r) vs r
    r_exp = np.geomspace(0.15, 6.0, 400)
    K_exp_expr = sp.sympify(results["test1_symbolic_curvatures"]["K_exp_formula"]).subs(sp.Symbol("rg"), 1.0)
    K_exp_fn = sp.lambdify(sp.Symbol("r"), K_exp_expr, "numpy")
    K_exp_arr = K_exp_fn(r_exp)

    ax.loglog(R_arr, K_sch, lw=2.2, ls="--", color="#d62728", label="Closure I: Schwarzschild (singular $R^{-6}$)")
    ax.loglog(R_arr, K_reg, lw=2.3, color="#1f77b4", label=r"Closure III: Vacuum-floor ($r_0=0.5\,r_g$, $K(0)=24/r_0^4$)")
    ax.loglog(r_exp, K_exp_arr, lw=2.3, ls="-.", color="#2ca02c", label=r"Closure II: Exp. $e^{-2r_g/r}$ (finite, throat $r=r_g$)")
    ax.set_xlabel(r"Radial coordinate $R / r_g$ (or $r / r_g$)")
    ax.set_ylabel(r"Kretschmann scalar $K \cdot r_g^4$")
    ax.set_title("1. Singularity Resolution & Curvature Bounds")
    ax.set_ylim(1e-3, 1e6)
    ax.legend(fontsize=7.6)
    ax.grid(True, which="both", alpha=0.25)

    # Panel 2: EHT Shadow Radius Deviation vs Closures I, II, III
    ax = axes[0, 1]
    t2 = results["test2_eht_shadows"]
    r0s = np.array(t2["r0_scan"])
    d_reg = np.array(t2["delta_reg_scan"]) * 100.0
    vlti = OBSERVATIONS["EHT_SgrA_delta_VLTI"]
    keck = OBSERVATIONS["EHT_SgrA_delta_Keck"]
    ax.axhspan((vlti["value"] - vlti["err_minus"]) * 100, (vlti["value"] + vlti["err_plus"]) * 100,
               color="#1f77b4", alpha=0.14, label=r"EHT Sgr A* VLTI ($1\sigma$)")
    ax.axhspan((keck["value"] - keck["err_minus"]) * 100, (keck["value"] + keck["err_plus"]) * 100,
               color="#ff7f0e", alpha=0.12, label=r"EHT Sgr A* Keck ($1\sigma$)")
    ax.plot(r0s, d_reg, lw=2.4, color="#1f77b4", label="Closure III: Regular BH ($r_0/r_g$)")
    ax.axhline(0.0, color="black", lw=1.1, ls=":", label=r"Closure I / Planck floor ($0\%$)")
    ax.axhline(t2["delta_Exponential_vs_GR"] * 100.0, color="#2ca02c", lw=2.2, ls="--",
               label=f"Closure II: Exp. $2e/(3\\sqrt{{3}})-1 = +{t2['delta_Exponential_vs_GR']*100:.2f}\\%$")
    ax.set_xlabel(r"Core floor parameter $r_0 / r_g$ (horizon exists for $\leq 0.770$)")
    ax.set_ylabel(r"Shadow shift $\delta = (b_{\rm sh} - b_{\rm GR}) / b_{\rm GR}$ [%]")
    ax.set_title("2. EHT Sgr A* Shadow Discrimination Test")
    ax.set_ylim(-18.0, 10.0)
    ax.legend(fontsize=7.5, loc="lower left")
    ax.grid(alpha=0.3)

    # Panel 3: Effective Wave Potential V_eff(r) — Closure I vs II vs III
    ax = axes[0, 2]
    R_v = np.linspace(2.01, 10.0, 400)
    V_sch_s = (1.0 - 2.0 / R_v) * (6.0 / R_v**2 + 2.0 / R_v**3)
    r_v2 = np.linspace(0.6, 10.0, 400)
    V_exp_s = np.exp(-4.0 / r_v2) * (6.0 / r_v2**2 + 2.0 / r_v2**3 - 1.0 / r_v2**4)
    # Regular BH r0 = 0.70 (outer horizon R_+ = 1.653)
    r0_p = 0.70
    R_v3 = np.linspace(1.66, 10.0, 400)
    f3 = 1.0 - 2.0 * R_v3**2 / (R_v3**3 + 2.0 * r0_p**2)
    fp3 = 2.0 * R_v3 * (R_v3**3 - 4.0 * r0_p**2) / ((R_v3**3 + 2.0 * r0_p**2)**2)
    V_reg_s = f3 * (6.0 / R_v3**2 + fp3 / R_v3)

    ax.plot(R_v, V_sch_s, lw=2.3, color="#1f77b4", label=r"Closure I: Schwarzschild ($\ell=2$)")
    ax.plot(R_v3, V_reg_s, lw=2.2, ls="--", color="#9467bd", label=r"Closure III: Regular BH ($r_0=0.70\,r_g$)")
    ax.plot(r_v2, V_exp_s, lw=2.3, ls="-.", color="#2ca02c", label="Closure II: Exp. (wormhole throat $r=r_g$)")
    ax.axvline(1.0, color="#2ca02c", lw=0.9, ls=":")
    ax.set_xlabel(r"Radial coordinate $R / r_g$ (or $r / r_g$)")
    ax.set_ylabel(r"Effective potential $V_{\ell=2} \cdot r_g^2$")
    ax.set_title("3. Wave Barrier & QNM / Echo Cavity")
    ax.set_xlim(0.5, 9.0)
    ax.set_ylim(-0.02, 0.30)
    ax.legend(fontsize=7.6)
    ax.grid(alpha=0.3)

    # Panel 4: GW Echo Delay Time vs BH Mass (Closure III Planck Floor vs Closure II Throat)
    ax = axes[1, 0]
    M_arr = np.geomspace(5.0, 1.0e7, 200)
    c0 = CONSTANTS["c0_m_s"]
    rg_sun = CONSTANTS["rg_sun_m"]
    r0_p = 2.0 * CONSTANTS["l_P_m"]
    dt_planck = np.array([
        2.0 * (m * rg_sun) * (1.0 + 4.0 * math.log(2.0 * math.sqrt(2.0) * m * rg_sun / r0_p)) / c0
        for m in M_arr
    ])
    dr_exp = results["test3_qnm_echoes"]["echo_Exp_throat_drstar_over_rg"]
    dt_exp = 2.0 * dr_exp * (M_arr * rg_sun / c0)
    ax.loglog(M_arr, dt_planck, lw=2.4, color="#1f77b4", label=r"Closure III: Planck floor ($r_0 = 2\ell_P$)")
    ax.loglog(M_arr, dt_exp, lw=2.3, ls="--", color="#2ca02c", label=f"Closure II: Exp. throat ($\\Delta r_* = {dr_exp:.2f}\\,r_g$)")
    ax.scatter([62.0, 4.297e6],
               [results["test3_qnm_echoes"]["echo_Planck_GW150914_62Msun_ms"] * 1e-3,
                results["test3_qnm_echoes"]["echo_Planck_SgrA_hours"] * 3600.0],
               color="#d62728", zorder=5, s=45, label="GW150914 (62 $M_\\odot$) & Sgr A*")
    ax.set_xlabel(r"Black hole mass $M / M_\odot$")
    ax.set_ylabel(r"Echo cavity delay $\Delta t_{\mathrm{echo}}$ [s]")
    ax.set_title("4. Gravitational-Wave Echo Timing")
    ax.legend(fontsize=7.8)
    ax.grid(True, which="both", alpha=0.25)

    # Panel 5: Strong Inviscid Swirl — Kerr Horizon, Ergosphere & ISCO vs Spin a_*
    ax = axes[1, 1]
    a_grid = np.linspace(0.0, 0.9999, 250)
    r_h = 1.0 + np.sqrt(1.0 - a_grid**2)
    r_ergo = np.full_like(a_grid, 2.0)
    def bpt_vec(a_arr, pro):
        Z1 = 1.0 + ((1.0 - a_arr**2)**(1.0/3.0)) * ((1.0 + a_arr)**(1.0/3.0) + (1.0 - a_arr)**(1.0/3.0))
        Z2 = np.sqrt(3.0 * a_arr**2 + Z1**2)
        s = -1.0 if pro else +1.0
        return 3.0 + Z2 + s * np.sqrt((3.0 - Z1) * (3.0 + Z1 + 2.0 * Z2))
    r_ip = bpt_vec(a_grid, True)
    r_ir = bpt_vec(a_grid, False)
    ax.plot(a_grid, r_ir, lw=2.1, ls=":", color="#7f7f7f", label="Retrograde ISCO")
    ax.plot(a_grid, r_ip, lw=2.4, color="#1f77b4", label="Prograde ISCO")
    ax.plot(a_grid, r_ergo, lw=2.1, ls="--", color="#ff7f0e", label=r"Equatorial ergosphere ($|\mathbf{v}_d|=c_{\rm loc}$)")
    ax.plot(a_grid, r_h, lw=2.3, color="#d62728", label=r"Event horizon $R_+/r_g$")
    ax.fill_between(a_grid, r_h, r_ergo, color="#ff7f0e", alpha=0.14, label="Ergoregion (swirl drag)")
    ax.set_xlabel(r"Dimensionless spin $a_* = c_0 J / (G M^2)$")
    ax.set_ylabel(r"Radius $R / r_g$")
    ax.set_title("5. Rotating Swirl: Ergosphere & ISCO")
    ax.legend(fontsize=7.4, loc="upper left")
    ax.grid(alpha=0.3)

    # Panel 6: Relativistic Neutron Star M-R Curves (SLy & APR4) vs NICER (2019-2024)
    ax = axes[1, 2]
    ns = results["test5_neutron_stars"]
    ax.plot(ns["SLy"]["curve_R"], ns["SLy"]["curve_M"], lw=2.4, color="#1f77b4",
            label=f"SLy+crust ($M_{{\\max}}={ns['SLy']['M_max_Msun']:.2f}, \\Lambda_{{1.4}}={ns['SLy']['Lambda_1p4']:.0f}$)")
    ax.plot(ns["APR4"]["curve_R"], ns["APR4"]["curve_M"], lw=2.4, color="#2ca02c",
            label=f"APR4+crust ($M_{{\\max}}={ns['APR4']['M_max_Msun']:.2f}, \\Lambda_{{1.4}}={ns['APR4']['Lambda_1p4']:.0f}$)")

    # Plot NICER error bars with exact asymmetric uncertainties
    nicer_pts = [
        ("J0740 (Salmi+24)", 12.49, 1.28, 0.88, 2.073, 0.07, "#d62728"),
        ("J0030 (Riley+19)", 12.71, 1.14, 1.19, 1.34, 0.15, "#9467bd"),
        ("J0437 (Choudhury+24)", 11.36, 0.95, 0.63, 1.418, 0.037, "#ff7f0e"),
    ]
    for lbl, r_o, ep, em, m_o, dm, col in nicer_pts:
        ax.errorbar([r_o], [m_o], xerr=[[em], [ep]], yerr=[[dm], [dm]], fmt="o",
                    color=col, capsize=3.5, lw=1.6, ms=5.5, label=lbl)

    ax.set_xlabel(r"Neutron star radius $R$ [km]")
    ax.set_ylabel(r"Gravitational mass $M / M_\odot$")
    ax.set_title("6. Relativistic Neutron Stars (TOV + NICER)")
    ax.set_xlim(9.5, 15.5)
    ax.set_ylim(0.8, 2.35)
    ax.legend(fontsize=7.3, loc="lower left")
    ax.grid(alpha=0.3)

    fig.suptitle("Stage 2 Verification: Strong Gravity — Black Holes, Shadows, QNMs, Ergosphere & Neutron Stars", fontsize=13.3, fontweight="bold")
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(out_png)
    plt.close(fig)


def main():
    out_dir = Path(__file__).resolve().parent
    print("=== Stage 2 Strong-Gravity Verification Engine (python -I) ===")

    t1 = run_test1_symbolic_curvatures()
    print(f"[Test 1] Curvatures & NEC:")
    print(f"         Closure I  (Schw):   K = {t1['K_schwarzschild']} (SINGULAR)")
    print(f"         Closure II (Exp):    K_max = {t1['K_exp_max_in_rg_m4']:.4f} rg^-4 at r={t1['K_exp_max_at_r_over_rg']:.4f} rg; K(0+) = {t1['K_exp_limit_r_to_0']}")
    print(f"                              Wormhole throat R_min = {t1['exp_throat_R_areal_over_rg']:.4f} rg, C_throat = {t1['exp_throat_capacity_C']:.4f}")
    print(f"                              NEC G00+G11 = {t1['exp_NEC_G00_plus_G11_formula']} (at throat: {t1['exp_NEC_at_throat_rg1']:+.4f} -> VIOLATES NEC!)")
    print(f"         Closure III (Floor): K(0) = {t1['K_regular_floor_origin']}; horizon requires rg >= {t1['regular_BH_rg_crit_over_r0']:.6f} r0")

    t2 = run_test2_eht_shadows()
    print(f"[Test 2] EHT Shadows (analytic / ray-traced):")
    print(f"         Closure I  (Schw):   b_sh = {t2['b_sh_Schwarzschild_analytic']:.6f} / {t2['b_sh_Schwarzschild_raytraced']:.6f} rg (VLTI pull: {t2['pull_GR_vs_EHT_SgrA_VLTI_sigma']:+.2f} sigma)")
    print(f"         Closure II (Exp):    b_sh = {t2['b_sh_Exponential_analytic']:.6f} / {t2['b_sh_Exponential_raytraced']:.6f} rg (delta = {t2['delta_Exponential_vs_GR']*100:+.3f}%; VLTI: {t2['pull_Exp_vs_EHT_SgrA_VLTI_sigma']:+.2f}s, Keck: {t2['pull_Exp_vs_EHT_SgrA_Keck_sigma']:+.2f}s, M87*: {t2['pull_Exp_vs_EHT_M87_sigma']:+.2f}s)")
    print(f"         Closure III (Floor): Planck shift = {t2['reg_BH_Planck_SgrA_delta_b_over_b']:.2e}; extremal r0=0.76rg -> delta = {t2['reg_BH_extremal_delta_vs_GR']*100:+.2f}%")

    t3 = run_test3_qnm_and_echoes()
    print(f"[Test 3] QNM (3rd-order WKB) & Echoes:")
    print(f"         Schw axial l=2:  M*omega = {t3['WKB3_Schw_axial_l2_Momega_re']:.5f} {t3['WKB3_Schw_axial_l2_Momega_im']:+.5f}i (vs Leaver {t3['Leaver_exact_Schw_axial_l2_re']:.5f} {t3['Leaver_exact_Schw_axial_l2_im']:+.5f}i; err {t3['WKB3_vs_Leaver_re_rel_err']*100:.2f}% / {t3['WKB3_vs_Leaver_im_rel_err']*100:.2f}%)")
    print(f"         Scalar l=2 Schw vs Exp: {t3['WKB3_Schw_scalar_l2_re']:.5f}{t3['WKB3_Schw_scalar_l2_im']:+.5f}i vs {t3['WKB3_Exp_scalar_l2_re']:.5f}{t3['WKB3_Exp_scalar_l2_im']:+.5f}i (shift Re {t3['Exp_vs_Schw_scalar_re_shift_pct']:+.2f}%, Im {t3['Exp_vs_Schw_scalar_im_shift_pct']:+.2f}%)")
    print(f"         Planck-floor echoes: 30 Msun = {t3['echo_Planck_30Msun_ms']:.2f} ms, GW150914 (62 Msun) = {t3['echo_Planck_GW150914_62Msun_ms']:.2f} ms, Sgr A* = {t3['echo_Planck_SgrA_hours']:.2f} hr")
    print(f"         Exp-throat prompt echo (GW150914 62 Msun): {t3['echo_Exp_throat_GW150914_ms']:.3f} ms (dr* = {t3['echo_Exp_throat_drstar_over_rg']:.3f} rg -> PROMPT overlap with ringdown!)")

    t4 = run_test4_kerr_swirl_ergosphere()
    print(f"[Test 4] Kerr Swirl Ergosphere: ISCO(a=0)={t4['a0_ISCO_exact']:.4f}, ISCO(a=1)={t4['a1_ISCO_prograde_exact']:.4f} / {t4['a1_ISCO_retrograde_exact']:.4f} rg; max Penrose extraction = {t4['a1_penrose_max_fraction']*100:.4f}%")

    t5 = run_test5_neutron_stars()
    for name in ["SLy", "APR4"]:
        d = t5[name]
        print(f"[Test 5] NS {name:4s}: M_max={d['M_max_Msun']:.3f} Msun, R_1.4={d['R_1p4_km']:.2f} km, Lambda_1.4={d['Lambda_1p4']:.1f} (<=580: {d['pulls']['GW170817_Lambda1p4_pass_lt_580']}), R_2.073={d['R_2p073_km']}")

    results = {
        "metadata": {
            "stage": "Stage 2 — Strong Gravity (BH Closures, EHT Shadows, QNM/Echoes, Kerr Swirl, Neutron Stars)",
            "python_version": sys.version.split()[0],
            "numpy_version": np.__version__,
            "scipy_version": scipy.__version__,
            "sympy_version": sp.__version__,
        },
        "inputs_constants": CONSTANTS,
        "inputs_observations": OBSERVATIONS,
        "test1_symbolic_curvatures": t1,
        "test2_eht_shadows": t2,
        "test3_qnm_echoes": t3,
        "test4_kerr_swirl": t4,
        "test5_neutron_stars": t5,
    }

    out_json = out_dir / "results_stage2_strong_gravity.json"
    json_bytes = json.dumps(results, indent=2, sort_keys=True).encode("utf-8")
    out_json.write_bytes(json_bytes)
    sha16 = hashlib.sha256(json_bytes).hexdigest()[:16]

    out_png = out_dir / "fig_stage2_strong_gravity.png"
    generate_stage2_figure(results, out_png)
    print(f"\nSaved JSON: {out_json} (sha256[:16] = {sha16})")
    print(f"Saved FIG:  {out_png}")


if __name__ == "__main__":
    main()
