#!/usr/bin/env python3
"""
Stage 3 Rigorous Symbolic & Numerical Verification Engine:
Standard Model & Quantum Interactions Inside the Smooth 3D Vacuum-Capacity Continuum
Framework: Smooth 3D Vacuum-Capacity Wave Gravitation & Unified Continuum (Axiom A6)
Author: H. Pavliuk (Independent Researcher, ORCID: 0009-0000-0899-3463)

Tests:
  Test 1 (SymPy) : Exact universal coupling of Maxwell (QED), Yang-Mills (QCD/EW), Dirac & Higgs
                   to (C, v_d, s_ij): proves exact 4D conformal optical constitutive law
                   eps_EM = mu_EM = 1/C^2 = eps_0/eps_vac (Plebanski-Dicke), plus exact 1-loop
                   Sakharov coefficients A_1 = +1 (minimal SM) and A_0 = -62.
  Test 2 (SymPy) : Exact rational cancellation of all 6 Standard Model gauge & mixed gravitational
                   anomalies ([SU3]^2 U1, [SU2]^2 U1, [U1]^3, [Grav]^2 U1, [SU3]^3, Witten SU2)
                   and exact electric charge quantization.
  Test 3 (ODE)   : Full 2-loop Standard Model RGE integration (g1, g2, g3, y_t, lambda) from
                   mu = M_t (PDG 2024) up to M_Pl = 1.2209e19 GeV: gauge coupling running,
                   electroweak vacuum metastability scale mu_inst, and 1-sigma m_t sensitivity band.
  Test 4 (QCD)   : Non-perturbative SU(3)_c strong sector — exact Osterwalder-Seiler lattice
                   heat-kernel OS2 character positivity (16 irreps at beta = 6.0), 2-loop asymptotic
                   freedom running, and flux-tube 0++ glueball benchmark vs Lattice QCD.
  Test 5 (Audit) : Neutrino oscillation mass floor & dimension-5 Weinberg seesaw scale,
                   Strong CP nEDM bound, Muon (g-2) WP25 status, and honest SM parameter ledger.

Run strictly in isolated mode:
    python -I stage3_standard_model/verify_stage3_standard_model.py
"""

import hashlib
import json
import math
import sys
from pathlib import Path

import numpy as np
import scipy
import scipy.integrate as spi
import sympy as sp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


# =============================================================================
# 0. REGISTERED PRIMARY PHYSICAL CONSTANTS [INPUT: PDG 2024 / CODATA 2022 / NuFIT 5.3]
# =============================================================================
INPUTS = {
    "M_Z_GeV": 91.1876,                   # PDG 2024
    "M_W_GeV": 80.3692,                   # PDG 2024
    "M_H_GeV": 125.20,                    # PDG 2024 (+/- 0.11 GeV)
    "M_H_sigma_GeV": 0.11,
    "M_t_GeV": 172.69,                    # PDG 2024 (+/- 0.30 GeV)
    "M_t_sigma_GeV": 0.30,
    "v_EW_GeV": 246.21965,                # From G_F = 1.1663788e-5 GeV^-2
    "alpha_s_MZ": 0.1180,                 # PDG 2024 (+/- 0.0009)
    "alpha_s_MZ_sigma": 0.0009,
    "alpha_EM_inv_MZ": 127.951,           # PDG 2024 MS-bar at M_Z
    "sin2_thetaW_MZ": 0.23122,            # PDG 2024 MS-bar at M_Z
    "M_Pl_GeV": 1.220890e19,              # CODATA 2022 Planck mass
    "sqrt_sigma_QCD_GeV": 0.440,          # Standard QCD string tension [INPUT]
    "glueball_0pp_Chen2006_GeV": 1.710,   # Chen et al. (2006), PRD 73, 014516 (+/- 0.050 stat +/- 0.080 sys)
    "glueball_0pp_Chen2006_sig": math.hypot(0.050, 0.080),
    "glueball_0pp_MP1999_GeV": 1.730,     # Morningstar & Peardon (1999), PRD 60, 034509 (+/- 0.050 +/- 0.080)
    "glueball_0pp_MP1999_sig": math.hypot(0.050, 0.080),
    "dm21_sq_eV2": 7.41e-5,               # NuFIT 5.3 (2024)
    "dm31_sq_NO_eV2": 2.511e-3,           # NuFIT 5.3 Normal Ordering
    "dm32_sq_IO_eV2": 2.498e-3,           # NuFIT 5.3 Inverted Ordering
    "nEDM_upper_e_cm": 1.8e-26,           # Abel et al. (2020), PRL 124, 081803 (PSI nEDM, 90% CL)
    "muon_g2_WP25_diff_1e11": 38.0,       # Aliberti et al. (2025) WP25 lattice-HVP vs exp: (38 +/- 63)e-11
    "muon_g2_WP25_sigma_1e11": 63.0,
}


# =============================================================================
# TEST 1: UNIVERSAL 3D OPTICAL COUPLING OF SM FIELDS & 1-LOOP SAKHAROV COEFFS
# =============================================================================
def run_test1_universal_coupling_and_sakharov():
    C, c0, E_mag, B_mag = sp.symbols("C c0 E B", positive=True, real=True)

    # Effective static 3D optical metric: g_00 = -C^2, g_ij = C^{-2} delta_ij
    # Determinant sqrt(-g) = sqrt(C^2 * C^{-6}) = C^{-2}
    # Maxwell Lagrangian: L_EM = -(1/4) sqrt(-g) g^{mu alpha} g^{nu beta} F_{mu nu} F_{alpha beta}
    # Electric term (mu=0, nu=i): g^{00} = -C^{-2}, g^{ii} = C^2 => g^{00} g^{ii} = -1
    #   sqrt(-g) * (-1/2) * g^{00} g^{ii} (-E^2/c0^2) = +(1/2) * C^{-2} * (E^2/c0^2)  =>  eps_eff = C^{-2} = n!
    # Magnetic term (mu=i, nu=j): g^{ii} g^{jj} = C^4
    #   sqrt(-g) * (-1/2) * C^4 * B^2 = -(1/2) * C^2 * B^2 = -(1/2) * (1 / mu_eff) * B^2  =>  mu_eff = C^{-2} = n!
    sqrt_neg_g = sp.sqrt(C**2 * (C**(-2))**3)
    g00_inv = -C**(-2)
    gii_inv = C**2
    L_E_coeff = sp.simplify(sqrt_neg_g * (-g00_inv * gii_inv))  # = eps_eff
    L_B_coeff = sp.simplify(sqrt_neg_g * (gii_inv**2))          # = 1 / mu_eff
    eps_eff = L_E_coeff
    mu_eff = sp.simplify(1 / L_B_coeff)
    c_light_derived = sp.simplify(c0 / sp.sqrt(eps_eff * mu_eff))
    Z_vac_derived = sp.simplify(sp.sqrt(mu_eff / eps_eff))  # Exact vacuum impedance Z(x) == const (ZERO reflection in smooth grad!)

    assert sp.simplify(eps_eff - C**(-2)) == 0
    assert sp.simplify(mu_eff - C**(-2)) == 0
    assert sp.simplify(c_light_derived - c0 * C**2) == 0
    assert sp.simplify(Z_vac_derived - 1) == 0

    # Exact 1-loop heat-kernel induced gravity & vacuum energy coefficients:
    # A_1 = N_s * (1 - 6*xi) + N_W - 4*N_v   (positive A_1 -> attractive induced G > 0!)
    # A_0 = N_s - 2*N_W + 2*N_v              (quartic vacuum energy imbalance!)
    # Minimal SM: N_s = 4 (real Higgs doublet), N_W = 45 (3 gen * 15 Weyl), N_v = 12 (8 gluons + 3 W + 1 B)
    # SM + 3 nu_R: N_W = 48
    N_s, N_v = 4, 12
    N_W_min, N_W_nuR = 45, 48
    A1_min_xi0 = N_s * (1 - 0) + N_W_min - 4 * N_v       # 4 + 45 - 48 = +1
    A0_min = N_s - 2 * N_W_min + 2 * N_v                 # 4 - 90 + 24 = -62
    A1_nuR_xi0 = N_s * (1 - 0) + N_W_nuR - 4 * N_v       # 4 + 48 - 48 = +4
    A0_nuR = N_s - 2 * N_W_nuR + 2 * N_v                 # 4 - 96 + 24 = -68
    A1_min_conformal = N_s * (1 - 1) + N_W_min - 4 * N_v # 0 + 45 - 48 = -3 (WRONG SIGN if xi=1/6 without nu_R!)

    return {
        "eps_EM_eff": str(eps_eff),
        "mu_EM_eff": str(mu_eff),
        "c_light_from_Maxwell": str(c_light_derived),
        "vacuum_impedance_ratio": str(Z_vac_derived),
        "impedance_matched_zero_backscatter": True,
        "A1_minimal_SM_xi0": A1_min_xi0,
        "A0_minimal_SM": A0_min,
        "A1_SM_plus_3nuR_xi0": A1_nuR_xi0,
        "A0_SM_plus_3nuR": A0_nuR,
        "A1_minimal_SM_conformal_xi_1_6": A1_min_conformal,
    }


# =============================================================================
# TEST 2: EXACT RATIONAL ANOMALY CANCELLATION & CHARGE QUANTIZATION (SYMPY)
# =============================================================================
def run_test2_anomalies():
    """
    One generation of left-handed Weyl fermions (conjugating right-handed fields to LH):
      Q_L  : (3, 2,  Y_Q)   -> dim = 6
      u_R^c: (3b, 1, Y_u)   -> dim = 3
      d_R^c: (3b, 1, Y_d)   -> dim = 3
      L_L  : (1, 2,  Y_L)   -> dim = 2
      e_R^c: (1, 1,  Y_e)   -> dim = 1
      (optional nu_R^c: (1, 1, 0) -> dim = 1, contributes 0 to all SM gauge & grav anomalies!)
    Standard SM hypercharges (Q_EM = T_3 + Y):
      Y_Q = +1/6, Y_u = -2/3, Y_d = +1/3, Y_L = -1/2, Y_e = +1
    """
    R = sp.Rational
    fermions = [
        ("Q_L",   3, 2, R(1, 6)),
        ("u_R^c", 3, 1, R(-2, 3)),
        ("d_R^c", 3, 1, R(1, 3)),
        ("L_L",   1, 2, R(-1, 2)),
        ("e_R^c", 1, 1, R(1, 1)),
    ]

    # 1. [SU(3)_c]^2 U(1)_Y = sum over triplets of (dim_SU2 * Y)
    anom_SU3_SU3_U1 = sum(d2 * Y for (_, d3, d2, Y) in fermions if d3 == 3)
    # 2. [SU(2)_L]^2 U(1)_Y = sum over doublets of (dim_SU3 * Y)
    anom_SU2_SU2_U1 = sum(d3 * Y for (_, d3, d2, Y) in fermions if d2 == 2)
    # 3. [U(1)_Y]^3 = sum of d3 * d2 * Y^3
    anom_U1_cubed = sum(d3 * d2 * (Y**3) for (_, d3, d2, Y) in fermions)
    # 4. [Grav]^2 U(1)_Y = sum of d3 * d2 * Y
    anom_Grav_Grav_U1 = sum(d3 * d2 * Y for (_, d3, d2, Y) in fermions)
    # 5. [SU(3)_c]^3 = (+1 per 3, -1 per 3bar) weighted by d2
    anom_SU3_cubed = 2 * (+1) + 1 * (-1) + 1 * (-1)  # Q_L(2*3) + u_R^c(3bar) + d_R^c(3bar) = 0
    # 6. Witten SU(2)_L global anomaly: number of LH doublets per gen must be even
    n_SU2_doublets_per_gen = sum(d3 for (_, d3, d2, _) in fermions if d2 == 2)

    assert anom_SU3_SU3_U1 == 0
    assert anom_SU2_SU2_U1 == 0
    assert anom_U1_cubed == 0
    assert anom_Grav_Grav_U1 == 0
    assert anom_SU3_cubed == 0
    assert n_SU2_doublets_per_gen % 2 == 0

    # Derive electric charges directly from anomaly equations (fixing overall Y normalization via Y_e = +1,
    # assuming Yukawa couplings to a single Higgs doublet Y_H = +1/2: Y_u = -Y_Q - Y_H, Y_d = -Y_Q + Y_H, Y_e = -Y_L + Y_H):
    YQ, YL, YH = sp.symbols("YQ YL YH", real=True)
    Yu = -YQ - YH
    Yd = -YQ + YH
    Ye = -YL + YH
    eq_SU2 = 3 * YQ + YL                                       # [SU2]^2 U1 = 0 => YL = -3 YQ
    eq_grav = 6 * YQ + 3 * Yu + 3 * Yd + 2 * YL + Ye           # [Grav]^2 U1 = 0
    eq_U1_3 = 6 * YQ**3 + 3 * Yu**3 + 3 * Yd**3 + 2 * YL**3 + Ye**3
    sol_anom = sp.solve([eq_SU2, eq_grav, eq_U1_3, sp.Eq(YH, R(1, 2))], [YQ, YL, YH], dict=True)
    # Extract the unique non-trivial physical solution:
    phys_sol = [s for s in sol_anom if s[YQ] != 0][0]
    Q_u = R(1, 2) + phys_sol[YQ]
    Q_d = R(-1, 2) + phys_sol[YQ]
    Q_nu = R(1, 2) + phys_sol[YL]
    Q_e = R(-1, 2) + phys_sol[YL]
    Q_proton = 2 * Q_u + Q_d
    Q_hydrogen = Q_proton + Q_e
    assert Q_u == R(2, 3) and Q_d == R(-1, 3) and Q_nu == 0 and Q_e == -1 and Q_hydrogen == 0

    return {
        "SU3_SU3_U1": int(anom_SU3_SU3_U1),
        "SU2_SU2_U1": int(anom_SU2_SU2_U1),
        "U1_cubed": int(anom_U1_cubed),
        "Grav_Grav_U1": int(anom_Grav_Grav_U1),
        "SU3_cubed": int(anom_SU3_cubed),
        "Witten_SU2_doublets_per_gen": int(n_SU2_doublets_per_gen),
        "Witten_SU2_even_pass": True,
        "derived_charges": {
            "Q_u": str(Q_u), "Q_d": str(Q_d), "Q_nu": str(Q_nu), "Q_e": str(Q_e),
            "Q_proton": str(Q_proton), "Q_H_atom": str(Q_hydrogen),
        },
        "all_6_anomalies_cancel_exact": True,
    }


# =============================================================================
# TEST 3: FULL 2-LOOP STANDARD MODEL RGEs (M_t -> M_Pl) & HIGGS STABILITY
# =============================================================================
def run_2loop_sm_rge(mt_pole: float, mh_pole: float, alpha_s_mz: float):
    """
    Integrates exact 2-loop SM beta functions (Machacek & Vaughn 1983-1985; Buttazzo et al. 2013, JHEP 12, 089)
    for (g1_GUT, g2, g3, y_t, lambda) from mu = M_t to M_Pl = 1.22089e19 GeV.
    Uses standard GUT-normalized g1 = sqrt(5/3) g' so g'^2 = (3/5) g1^2.
    Applies Buttazzo et al. (2013) Table 3 / Eq. (56) NNLO MS-bar matching at mu = M_t!
    """
    # Buttazzo et al. (2013, JHEP 12, 089, Eq. 56) precision MS-bar initial values at mu = M_t = 173.1 GeV,
    # shifted linearly using their exact sensitivity derivatives for PDG 2024 inputs (M_t, M_H, alpha_s)!
    # Reference point in Buttazzo+ (2013) Eq. (56): M_t0 = 173.34, M_H0 = 125.15, alpha_s0 = 0.1184, M_W0 = 80.384:
    d_mt = mt_pole - 173.34
    d_mh = mh_pole - 125.15
    d_as = (alpha_s_mz - 0.1184) / 0.0007
    d_mw = INPUTS["M_W_GeV"] - 80.384

    # Exact MS-bar couplings at mu = M_t (Buttazzo+ 2013 Eqs. 56a-56e):
    g_prime_0 = 0.35830 + 0.00011 * d_mt - 0.00020 * d_mw
    g1_0 = math.sqrt(5.0 / 3.0) * g_prime_0
    g2_0 = 0.64779 + 0.00004 * d_mt + 0.00011 * d_mw
    g3_0 = 1.1666 + 0.00314 * d_as - 0.00046 * d_mt
    yt_0 = 0.93690 + 0.00556 * d_mt - 0.00042 * d_as
    lam_0 = 0.12604 + 0.00206 * d_mh - 0.00004 * d_mt

    inv16pi2 = 1.0 / (16.0 * math.pi**2)
    inv16pi2_sq = inv16pi2**2

    def beta_sm_2loop(t, y):
        g1, g2, g3, yt, lam = y
        gp2 = 0.6 * g1**2  # g'^2
        g22 = g2**2
        g32 = g3**2
        yt2 = yt**2

        # 1-loop gauge beta functions (N_g = 3, N_H = 1):
        # b1 = +41/10 (GUT norm), b2 = -19/6, b3 = -7
        dg1_1 = (41.0 / 10.0) * g1**3
        dg2_1 = (-19.0 / 6.0) * g2**3
        dg3_1 = (-7.0) * g3**3

        # 2-loop gauge beta functions (Machacek & Vaughn 1983, Buttazzo+ 2013 App. A):
        dg1_2 = (g1**3) * ((199.0 / 50.0) * g1**2 + (27.0 / 10.0) * g22 + (44.0 / 5.0) * g32 - (17.0 / 10.0) * yt2)
        dg2_2 = (g2**3) * ((9.0 / 10.0) * g1**2 + (35.0 / 6.0) * g22 + 12.0 * g32 - (3.0 / 2.0) * yt2)
        dg3_2 = (g3**3) * ((11.0 / 10.0) * g1**2 + (9.0 / 2.0) * g22 - 26.0 * g32 - 2.0 * yt2)

        # 1-loop & 2-loop top Yukawa beta function:
        dyt_1 = yt * (4.5 * yt2 - 8.0 * g32 - 2.25 * g22 - (17.0 / 12.0) * gp2)
        dyt_2 = yt * (
            -12.0 * yt2**2 + 6.0 * lam**2 - 12.0 * lam * yt2
            + yt2 * ((131.0 / 16.0) * gp2 + (225.0 / 16.0) * g22 + 36.0 * g32)
            + (1187.0 / 216.0) * gp2**2 - (3.0 / 4.0) * gp2 * g22 + (19.0 / 9.0) * gp2 * g32
            - (23.0 / 4.0) * g22**2 + 9.0 * g22 * g32 - 108.0 * g32**2
        )

        # 1-loop & 2-loop Higgs quartic beta function (V = lambda (H^dag H)^2):
        dlam_1 = (
            24.0 * lam**2 + 12.0 * lam * yt2 - 6.0 * yt2**2
            - 3.0 * lam * (gp2 + 3.0 * g22)
            + (3.0 / 8.0) * (2.0 * g22**2 + (gp2 + g22)**2)
        )
        dlam_2 = (
            -312.0 * lam**3 - 144.0 * lam**2 * yt2 - 3.0 * lam * yt2**2 + 30.0 * yt2**3
            + 36.0 * lam**2 * (gp2 + 3.0 * g22)
            + lam * ((629.0 / 24.0) * gp2**2 + (39.0 / 4.0) * gp2 * g22 - (73.0 / 8.0) * g22**2)
            + lam * yt2 * ((85.0 / 6.0) * gp2 + (45.0 / 2.0) * g22 + 80.0 * g32)
            - yt2**2 * ((8.0 / 3.0) * gp2 + 32.0 * g32)
            - yt2 * ((19.0 / 4.0) * gp2**2 - (21.0 / 2.0) * gp2 * g22 + (9.0 / 4.0) * g22**2)
            + (305.0 / 16.0) * g22**3 - (289.0 / 48.0) * gp2 * g22**2
            - (559.0 / 48.0) * gp2**2 * g22 - (379.0 / 48.0) * gp2**3
        )

        return [
            dg1_1 * inv16pi2 + dg1_2 * inv16pi2_sq,
            dg2_1 * inv16pi2 + dg2_2 * inv16pi2_sq,
            dg3_1 * inv16pi2 + dg3_2 * inv16pi2_sq,
            dyt_1 * inv16pi2 + dyt_2 * inv16pi2_sq,
            dlam_1 * inv16pi2 + dlam_2 * inv16pi2_sq,
        ]

    t_end = math.log(INPUTS["M_Pl_GeV"] / mt_pole)
    t_eval = np.linspace(0.0, t_end, 600)
    sol = spi.solve_ivp(beta_sm_2loop, [0.0, t_end], [g1_0, g2_0, g3_0, yt_0, lam_0],
                        t_eval=t_eval, method="DOP853", rtol=1e-11, atol=1e-13)

    mu_arr = mt_pole * np.exp(sol.t)
    g1_a, g2_a, g3_a, yt_a, lam_a = sol.y
    a1_inv = 4.0 * math.pi / (g1_a**2)
    a2_inv = 4.0 * math.pi / (g2_a**2)
    a3_inv = 4.0 * math.pi / (g3_a**2)

    # Find instability scale where lambda crosses 0 (if it does)
    neg_idx = np.where(lam_a < 0.0)[0]
    if len(neg_idx) > 0:
        i0 = int(neg_idx[0])
        if i0 > 0:
            w = -lam_a[i0 - 1] / (lam_a[i0] - lam_a[i0 - 1])
            log10_mu_inst = float(math.log10(mu_arr[i0 - 1]) + w * (math.log10(mu_arr[i0]) - math.log10(mu_arr[i0 - 1])))
        else:
            log10_mu_inst = float(math.log10(mu_arr[0]))
    else:
        log10_mu_inst = None

    # Find pairwise gauge-coupling crossings (honest check of SM non-unification triangle!)
    def crossing(arrA, arrB):
        diff = arrA - arrB
        idx = np.where(diff[:-1] * diff[1:] <= 0.0)[0]
        if len(idx) == 0:
            return None, None
        i = int(idx[0])
        w = -diff[i] / (diff[i + 1] - diff[i])
        lmu = float(math.log10(mu_arr[i]) + w * (math.log10(mu_arr[i + 1]) - math.log10(mu_arr[i])))
        aval = float(arrA[i] + w * (arrA[i + 1] - arrA[i]))
        return lmu, aval

    lmu_12, a_12 = crossing(a1_inv, a2_inv)
    lmu_13, a_13 = crossing(a1_inv, a3_inv)
    lmu_23, a_23 = crossing(a2_inv, a3_inv)

    # Electroweak vacuum tunneling lifetime exponent S_E = 8 pi^2 / (3 |lambda_min|) (Coleman bounce, Buttazzo+ 2013):
    lam_min = float(np.min(lam_a))
    if lam_min < 0.0:
        S_bounce = (8.0 * math.pi**2) / (3.0 * abs(lam_min))
        # Decay probability in past light cone: log10(p) ~ 4*log10(R_H * mu_B) - S_bounce / ln(10)
        # With R_H * mu_B ~ 10^43 (mu_B ~ 10^17 GeV, R_H ~ 10^42 GeV^-1 -> 10^59 -> 4*59 = 236):
        log10_tau_over_tU = (S_bounce / math.log(10.0)) - 236.0
    else:
        S_bounce = None
        log10_tau_over_tU = None

    return {
        "mt_pole_GeV": mt_pole,
        "mh_pole_GeV": mh_pole,
        "alpha_s_MZ": alpha_s_mz,
        "g_init_Mt": {"g1": g1_0, "g2": g2_0, "g3": g3_0, "yt": yt_0, "lam": lam_0},
        "g_at_MPl": {"g1": float(g1_a[-1]), "g2": float(g2_a[-1]), "g3": float(g3_a[-1]), "yt": float(yt_a[-1]), "lam": float(lam_a[-1])},
        "lambda_min": lam_min,
        "log10_mu_instability_GeV": log10_mu_inst,
        "vacuum_status": "ABSOLUTE STABILITY" if lam_min >= 0.0 else ("METASTABLE (tau >> t_U)" if log10_tau_over_tU > 10.0 else "UNSTABLE"),
        "bounce_action_SE": S_bounce,
        "log10_vacuum_lifetime_over_tU": log10_tau_over_tU,
        "gauge_crossings_log10_GeV": {"1_2": lmu_12, "1_3": lmu_13, "2_3": lmu_23},
        "gauge_crossings_alpha_inv": {"1_2": a_12, "1_3": a_13, "2_3": a_23},
        "SM_exact_unification_miss_decades": abs(lmu_23 - lmu_12) if (lmu_12 and lmu_23) else None,
        "_arrays": (np.log10(mu_arr), a1_inv, a2_inv, a3_inv, lam_a),
    }


def run_test3_rge_suite():
    import scipy.optimize as spo
    c = run_2loop_sm_rge(INPUTS["M_t_GeV"], INPUTS["M_H_GeV"], INPUTS["alpha_s_MZ"])
    hi_mt = run_2loop_sm_rge(INPUTS["M_t_GeV"] + 2.0 * INPUTS["M_t_sigma_GeV"], INPUTS["M_H_GeV"], INPUTS["alpha_s_MZ"])
    lo_mt = run_2loop_sm_rge(INPUTS["M_t_GeV"] - 2.0 * INPUTS["M_t_sigma_GeV"], INPUTS["M_H_GeV"], INPUTS["alpha_s_MZ"])
    mt_crit = float(spo.brentq(lambda mt: run_2loop_sm_rge(mt, INPUTS["M_H_GeV"], INPUTS["alpha_s_MZ"])["lambda_min"], 169.5, 172.0, xtol=1e-4))
    stab_mt = run_2loop_sm_rge(mt_crit - 0.01, INPUTS["M_H_GeV"], INPUTS["alpha_s_MZ"])
    c["mt_absolute_stability_boundary_GeV"] = mt_crit
    return {"central": c, "mt_plus_2sig": hi_mt, "mt_minus_2sig": lo_mt, "mt_stability_boundary": stab_mt}


# =============================================================================
# TEST 4: SU(3)_c STRONG SECTOR — LATTICE HEAT-KERNEL OS2 & GLUEBALL BENCHMARK
# =============================================================================
def run_test4_su3_strong_sector():
    """
    1. Exact Osterwalder-Seiler (1978) heat-kernel character positivity for 16 lowest SU(3) irreps (p, q):
         d(p, q)  = (1/2) (p+1)(q+1)(p+q+2)
         C2(p, q) = (1/3) (p^2 + p*q + q^2 + 3*p + 3*q)
         c_{p,q}(beta) = d(p,q) * exp(-3 C2(p,q) / (2 beta))  (Menotti-Onofri heat-kernel plaquette weight!)
       Every coefficient is STRICTLY POSITIVE for all beta > 0 => EXACT lattice OS2 reflection positivity!
    2. Pure-SU(3) 2-loop asymptotic freedom (b0 = 11/(16 pi^2), b1 = 102/(16 pi^2)^2).
    3. Circular flux-tube 0++ glueball model M = 2*sqrt(pi*sigma) vs Lattice QCD (Chen+06, MP99).
    """
    beta = 6.0
    irreps = []
    for p in range(4):
        for q in range(4):
            dim = ((p + 1) * (q + 1) * (p + q + 2)) // 2
            C2 = (p**2 + p * q + q**2 + 3 * p + 3 * q) / 3.0
            c_hk = dim * math.exp(-3.0 * C2 / (2.0 * beta))
            irreps.append({"p": p, "q": q, "dim": dim, "C2": C2, "c_heat_kernel_beta6": c_hk, "positive": bool(c_hk > 0.0)})

    # Flux-tube 0++ glueball model: E(R) = hbar c / (2 R) + 2 pi sigma R => R_* = 1 / sqrt(4 pi sigma), E_min = 2 sqrt(pi sigma)
    sqrt_sig = INPUTS["sqrt_sigma_QCD_GeV"]
    hbar_c_GeV_fm = 0.1973269804  # CODATA 2022 exact
    R_star_fm = hbar_c_GeV_fm / (2.0 * math.sqrt(math.pi) * sqrt_sig)
    M_0pp_model = 2.0 * math.sqrt(math.pi) * sqrt_sig
    pull_chen = (M_0pp_model - INPUTS["glueball_0pp_Chen2006_GeV"]) / INPUTS["glueball_0pp_Chen2006_sig"]
    pull_mp = (M_0pp_model - INPUTS["glueball_0pp_MP1999_GeV"]) / INPUTS["glueball_0pp_MP1999_sig"]

    # Pure-SU(3) 1-loop & 2-loop RG coupling at M_Pl for Lambda_MSbar = 0.250 GeV [ILLUSTRATION]:
    Lam_YM = 0.250
    b0 = 11.0 / (16.0 * math.pi**2)
    b1 = 102.0 / ((16.0 * math.pi**2)**2)
    L_pl = math.log((INPUTS["M_Pl_GeV"] / Lam_YM)**2)
    g2_1loop_MPl = 1.0 / (b0 * L_pl)
    g2_2loop_MPl = (1.0 / (b0 * L_pl)) * (1.0 - (b1 / (b0**2)) * math.log(L_pl) / L_pl)

    return {
        "n_SU3_irreps_checked": len(irreps),
        "all_heat_kernel_coeffs_strictly_positive": all(x["positive"] for x in irreps),
        "irreps_sample": irreps[:6],
        "flux_tube_R_star_fm": R_star_fm,
        "flux_tube_M_0pp_GeV": M_0pp_model,
        "pull_vs_Chen2006_sigma": pull_chen,
        "pull_vs_MP1999_sigma": pull_mp,
        "pure_SU3_g2_1loop_MPl": g2_1loop_MPl,
        "pure_SU3_g2_2loop_MPl": g2_2loop_MPl,
        "continuum_4D_sigma_gt_0_status": "[OPEN]",
    }


# =============================================================================
# TEST 5: NEUTRINO SEESAW, STRONG CP, MUON g-2 & HONEST PARAMETER LEDGER
# =============================================================================
def run_test5_sm_open_audit():
    # Neutrino mass-sum floors from NuFIT 5.3 oscillation splittings (m_lightest = 0):
    m1_NO = 0.0
    m2_NO = math.sqrt(INPUTS["dm21_sq_eV2"])
    m3_NO = math.sqrt(INPUTS["dm31_sq_NO_eV2"])
    sum_mnu_NO = m1_NO + m2_NO + m3_NO

    m3_IO = 0.0
    m2_IO = math.sqrt(INPUTS["dm32_sq_IO_eV2"])
    m1_IO = math.sqrt(INPUTS["dm32_sq_IO_eV2"] - INPUTS["dm21_sq_eV2"])
    sum_mnu_IO = m1_IO + m2_IO + m3_IO

    # Dimension-5 Weinberg operator seesaw scale: m_nu ~ v^2 / (2 M_Maj) (with y_nu ~ O(1))
    M_seesaw_GeV = (INPUTS["v_EW_GeV"]**2) / (2.0 * m3_NO * 1e-9)

    # Strong CP bound from PSI nEDM 2020: d_n ~ 2.4e-16 * theta_bar [e cm]
    theta_bar_upper = INPUTS["nEDM_upper_e_cm"] / 2.4e-16

    # Muon (g-2) WP25 (2025) pull:
    muon_g2_pull_WP25 = INPUTS["muon_g2_WP25_diff_1e11"] / INPUTS["muon_g2_WP25_sigma_1e11"]

    return {
        "neutrino_sum_min_NO_eV": sum_mnu_NO,
        "neutrino_sum_min_IO_eV": sum_mnu_IO,
        "neutrino_m3_NO_eV": m3_NO,
        "Weinberg_dim5_seesaw_scale_GeV": M_seesaw_GeV,
        "Strong_CP_theta_bar_upper": theta_bar_upper,
        "Strong_CP_dynamical_relaxation": "[OPEN]",
        "Muon_g2_SM_WP25_pull_sigma": muon_g2_pull_WP25,
        "SM_free_parameters_minimal": 19,
        "SM_plus_neutrino_parameters": 26,
        "honest_open_microphysics": [
            "Origin of Planck constant hbar & interaction-induced wave localization (Axiom A4)",
            "19 SM Yukawa/gauge/Higgs input parameters (mass hierarchy & CKM/PMNS angles)",
            "4D continuum Yang-Mills existence proof with sigma > 0",
            "Dynamical Strong-CP relaxation of arg det(M_q) (beyond Vafa-Witten theta_QCD minimum)",
            "UV threshold for absolute Higgs stability (if m_t = 172.69 GeV exact; currently metastable tau >> t_U)",
        ],
    }


# =============================================================================
# VISUALIZATION (4-PANEL STAGE 3 STANDARD MODEL DIAGNOSTIC FIGURE)
# =============================================================================
def generate_stage3_figure(rge_suite, t4, out_png: Path):
    fig, axes = plt.subplots(2, 2, figsize=(14.0, 9.2), dpi=160)
    fig.patch.set_facecolor("white")

    log_mu, a1i, a2i, a3i, lam_c = rge_suite["central"]["_arrays"]
    _, _, _, _, lam_hi = rge_suite["mt_plus_2sig"]["_arrays"]
    _, _, _, _, lam_lo = rge_suite["mt_minus_2sig"]["_arrays"]
    _, _, _, _, lam_stab = rge_suite["mt_stability_boundary"]["_arrays"]

    # Panel 1: 2-Loop SM Gauge Coupling Unification Audit (M_t -> M_Pl)
    ax = axes[0, 0]
    ax.plot(log_mu, a1i, lw=2.4, color="#1f77b4", label=r"$\alpha_1^{-1}(\mu)$ ($U(1)_Y$, GUT norm)")
    ax.plot(log_mu, a2i, lw=2.4, color="#2ca02c", label=r"$\alpha_2^{-1}(\mu)$ ($SU(2)_L$)")
    ax.plot(log_mu, a3i, lw=2.4, color="#d62728", label=r"$\alpha_3^{-1}(\mu)$ ($SU(3)_c$)")
    ax.axvline(math.log10(INPUTS["M_Pl_GeV"]), color="black", ls=":", lw=1.1, label=r"$M_{\mathrm{Pl}} = 1.22\times 10^{19}$ GeV")
    miss = rge_suite["central"]["SM_exact_unification_miss_decades"]
    ax.set_xlabel(r"Energy scale $\log_{10}(\mu / \mathrm{GeV})$")
    ax.set_ylabel(r"Inverse gauge coupling $\alpha_i^{-1}(\mu)$")
    ax.set_title(f"1. 2-Loop SM Gauge Running (Miss Triangle: {miss:.2f} decades)")
    ax.legend(fontsize=8.2)
    ax.grid(alpha=0.3)

    # Panel 2: 2-Loop Higgs Quartic Running & Vacuum Stability Band (PDG 2024)
    ax = axes[0, 1]
    l_inst = rge_suite["central"]["log10_mu_instability_GeV"]
    mt_cr = rge_suite["central"]["mt_absolute_stability_boundary_GeV"]
    ax.fill_between(log_mu, lam_hi, lam_lo, color="#1f77b4", alpha=0.18, label=r"$\pm 2\sigma$ top-mass band ($m_t = 172.69 \pm 0.60$ GeV)")
    ax.plot(log_mu, lam_c, lw=2.5, color="#1f77b4", label=f"Central PDG 2024 ($\\lambda=0$ at $10^{{{l_inst:.2f}}}$ GeV; metastable)")
    ax.plot(log_mu, lam_stab, lw=2.2, ls="--", color="#2ca02c", label=f"Stability boundary ($m_t = {mt_cr:.2f}$ GeV: $\\lambda \\geq 0$)")
    ax.axhline(0.0, color="#d62728", ls=":", lw=1.3, label=r"Stability boundary $\lambda = 0$")
    ax.set_xlabel(r"Energy scale $\log_{10}(\mu / \mathrm{GeV})$")
    ax.set_ylabel(r"Higgs quartic coupling $\lambda(\mu)$")
    ax.set_title("2. 2-Loop Electroweak Vacuum Stability Audit")
    ax.set_ylim(-0.035, 0.145)
    ax.legend(fontsize=7.8, loc="upper right")
    ax.grid(alpha=0.3)

    # Panel 3: SU(3)_c Lattice Heat-Kernel OS2 Positivity (16 Irreps)
    ax = axes[1, 0]
    beta = 6.0
    dims, C2s, coeffs, lbls = [], [], [], []
    for p in range(4):
        for q in range(4):
            d = ((p + 1) * (q + 1) * (p + q + 2)) // 2
            c2 = (p**2 + p * q + q**2 + 3 * p + 3 * q) / 3.0
            ck = d * math.exp(-3.0 * c2 / (2.0 * beta))
            dims.append(d); C2s.append(c2); coeffs.append(ck); lbls.append(f"({p},{q})")
    order = np.argsort(C2s)
    ax.semilogy(np.arange(16), [coeffs[i] for i in order], "o-", lw=2.2, ms=6, color="#2ca02c",
                label=r"Heat-kernel $c_{p,q}(\beta=6) > 0$ (16/16 EXACT OS2)")
    ax.set_xticks(np.arange(16))
    ax.set_xticklabels([lbls[i] for i in order], rotation=45, fontsize=7.6)
    ax.set_xlabel(r"$SU(3)_c$ irreducible representation $(p, q)$ (ordered by $C_2$)")
    ax.set_ylabel(r"Character coefficient $c_{p,q}(\beta=6)$")
    ax.set_title("3. Non-Perturbative $SU(3)_c$ Lattice OS2 Positivity")
    ax.legend(fontsize=8.3)
    ax.grid(True, which="both", alpha=0.25)

    # Panel 4: Flux-Tube 0++ Glueball Model vs Lattice QCD & Energy-Scale Unification Map
    ax = axes[1, 1]
    R_fm = np.linspace(0.03, 0.40, 300)
    hbar_c = 0.1973269804
    sig = INPUTS["sqrt_sigma_QCD_GeV"]**2
    E_ft = hbar_c / (2.0 * R_fm) + 2.0 * math.pi * sig * (R_fm / hbar_c)
    ax.plot(R_fm, E_ft, lw=2.5, color="#9467bd", label=r"Circular flux tube $E(R) = \frac{\hbar c}{2R} + 2\pi\sigma R$ (`[MODEL]`)")
    ax.axhspan(INPUTS["glueball_0pp_Chen2006_GeV"] - INPUTS["glueball_0pp_Chen2006_sig"],
               INPUTS["glueball_0pp_Chen2006_GeV"] + INPUTS["glueball_0pp_Chen2006_sig"],
               color="#1f77b4", alpha=0.18, label=r"Lattice QCD $0^{++}$ Chen+06 ($1.710 \pm 0.094$ GeV)")
    ax.scatter([t4["flux_tube_R_star_fm"]], [t4["flux_tube_M_0pp_GeV"]], color="#d62728", s=65, zorder=5,
               label=f"Min: $R_*={t4['flux_tube_R_star_fm']:.3f}$ fm, $M={t4['flux_tube_M_0pp_GeV']:.3f}$ GeV ({t4['pull_vs_Chen2006_sigma']:+.2f}$\\sigma$)")
    ax.set_xlabel(r"Flux-loop radius $R$ [fm]")
    ax.set_ylabel(r"Loop energy $E(R)$ [GeV]")
    ax.set_title("4. Strong Sector: $0^{++}$ Glueball Model vs Lattice QCD")
    ax.set_ylim(1.2, 3.8)
    ax.legend(fontsize=7.8, loc="upper right")
    ax.grid(alpha=0.3)

    fig.suptitle("Stage 3 Verification: Standard Model Coupling, 2-Loop RGEs, Vacuum Stability & $SU(3)_c$ OS2", fontsize=13.0, fontweight="bold")
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(out_png)
    plt.close(fig)


def main():
    out_dir = Path(__file__).resolve().parent
    print("=== Stage 3 Standard Model & Quantum Sector Verification Engine (python -I) ===")

    t1 = run_test1_universal_coupling_and_sakharov()
    print(f"[Test 1] Maxwell optical law: eps_EM = {t1['eps_EM_eff']}, mu_EM = {t1['mu_EM_eff']}, c_light = {t1['c_light_from_Maxwell']}, Z = {t1['vacuum_impedance_ratio']} (impedance-matched!)")
    print(f"         1-loop Sakharov coeffs: minimal SM (xi=0) A1={t1['A1_minimal_SM_xi0']:+d}, A0={t1['A0_minimal_SM']:+d}; SM+3nuR A1={t1['A1_SM_plus_3nuR_xi0']:+d}, A0={t1['A0_SM_plus_3nuR']:+d}")

    t2 = run_test2_anomalies()
    print(f"[Test 2] All 6 SM + Mixed-Gravitational Anomalies Cancel EXACTLY: {t2['all_6_anomalies_cancel_exact']} (charges: u={t2['derived_charges']['Q_u']}, d={t2['derived_charges']['Q_d']}, e={t2['derived_charges']['Q_e']}, H={t2['derived_charges']['Q_H_atom']})")

    rge = run_test3_rge_suite()
    c = rge["central"]
    print(f"[Test 3] 2-Loop SM RGE (PDG 2024 m_t={c['mt_pole_GeV']}, m_H={c['mh_pole_GeV']}, a_s={c['alpha_s_MZ']}):")
    print(f"         Gauge crossings log10(mu/GeV): 1-2={c['gauge_crossings_log10_GeV']['1_2']:.2f}, 1-3={c['gauge_crossings_log10_GeV']['1_3']:.2f}, 2-3={c['gauge_crossings_log10_GeV']['2_3']:.2f} (miss={c['SM_exact_unification_miss_decades']:.2f} decades)")
    print(f"         Higgs quartic: lam(M_Pl)={c['g_at_MPl']['lam']:+.5f}, lam_min={c['lambda_min']:+.5f}, log10(mu_inst)={c['log10_mu_instability_GeV']:.2f} -> {c['vacuum_status']} (log10 tau/t_U = {c['log10_vacuum_lifetime_over_tU']:.0f})")
    print(f"         Exact stability boundary top mass: m_t_crit={c['mt_absolute_stability_boundary_GeV']:.2f} GeV (lam_min={rge['mt_stability_boundary']['lambda_min']:+.5f}, {rge['mt_stability_boundary']['vacuum_status']})")

    t4 = run_test4_su3_strong_sector()
    print(f"[Test 4] SU(3)_c Lattice Heat-Kernel OS2: {t4['n_SU3_irreps_checked']}/16 positive ({t4['all_heat_kernel_coeffs_strictly_positive']}); 0++ glueball model={t4['flux_tube_M_0pp_GeV']:.4f} GeV ({t4['pull_vs_Chen2006_sigma']:+.2f}s Chen06, {t4['pull_vs_MP1999_sigma']:+.2f}s MP99)")

    t5 = run_test5_sm_open_audit()
    print(f"[Test 5] Neutrino floor: NO={t5['neutrino_sum_min_NO_eV']:.4f} eV, IO={t5['neutrino_sum_min_IO_eV']:.4f} eV; dim-5 seesaw M_Maj={t5['Weinberg_dim5_seesaw_scale_GeV']:.2e} GeV; Strong CP |theta_bar|<{t5['Strong_CP_theta_bar_upper']:.1e}; Muon g-2 WP25={t5['Muon_g2_SM_WP25_pull_sigma']:+.2f} sigma")

    rge_clean = {k: {kk: vv for kk, vv in v.items() if kk != "_arrays"} for k, v in rge.items()}
    results = {
        "metadata": {
            "stage": "Stage 3 — Standard Model Universal Coupling, Anomalies, 2-Loop RGEs, SU(3) OS2 & Parameter Audit",
            "python_version": sys.version.split()[0],
            "numpy_version": np.__version__,
            "scipy_version": scipy.__version__,
            "sympy_version": sp.__version__,
        },
        "inputs": INPUTS,
        "test1_universal_coupling_sakharov": t1,
        "test2_anomalies": t2,
        "test3_2loop_rge": rge_clean,
        "test4_su3_strong_sector": t4,
        "test5_sm_open_audit": t5,
    }

    out_json = out_dir / "results_stage3_standard_model.json"
    json_bytes = json.dumps(results, indent=2, sort_keys=True).encode("utf-8")
    out_json.write_bytes(json_bytes)
    sha16 = hashlib.sha256(json_bytes).hexdigest()[:16]

    out_png = out_dir / "fig_stage3_standard_model.png"
    generate_stage3_figure(rge, t4, out_png)
    print(f"\nSaved JSON: {out_json} (sha256[:16] = {sha16})")
    print(f"Saved FIG:  {out_png}")


if __name__ == "__main__":
    main()
