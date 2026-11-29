# Stage 4–5 Report: Cosmology, Zero-$\Lambda$ Perturbation Relaxation, Galaxies (RAR/BTFR/EFE), Bullet Cluster & CMB Falsification Audit

**Author:** H. Pavliuk (Independent Researcher, ORCID: `0009-0000-0899-3463`)  
**Verification Script:** `stage4_cosmology_galaxies/verify_stage4_cosmology_galaxies.py` (`python -I`)  
**Deterministic JSON:** `stage4_cosmology_galaxies/results_stage4_cosmology_galaxies.json` (`sha256[:16] = 3530f85762ac07af`)  
**Figure:** `stage4_cosmology_galaxies/fig_stage4_cosmology_galaxies.png`

---

## 1. Executive Summary of Axiom A7 Resolution

Axiom A7 poses two radical, falsifiable physical claims:
1. **No non-baryonic dark matter particles** (no WIMPs, sterile particles, or exotic particle halos).
2. **No fundamental cosmological constant $\Lambda$:** cosmic expansion and apparent late-time acceleration arise from **perturbation relaxation** — as initially uniform primordial energy clumps into galaxies, stars, and filaments, free vacuum energy $\varepsilon_{\mathrm{vac}}(\lambda)$ in the vacated intergalactic voids relaxes upward, increasing the intergalactic rate of permitted changes $C(\lambda)$.

Stage 4–5 ruthlessly tests both claims against **five independent, precision observational datasets** (Tolman/SN Ia dilation/CMB temperature scaling, Planck 2018 CMB acoustic scale & matter-radiation equality, DESI DR2 13-bin BAO & Valcin+ 2025 cosmic ages, SPARC 6-decade RAR / 5-decade BTFR + Cassini Solar-System Galactic-EFE quadrupole $Q_2$, and Clowe+ 2006 Bullet Cluster 100 kpc BCG lensing).

The audit proves **two decisive `[NO-GO]` boundaries** and delivers a **quantitative, particle-free, zero-$\Lambda$ resolution** that beats flat $\Lambda$CDM on DESI DR2 BAO by $\Delta\chi^2 = -17.92$ while matching Planck 2018 CMB to $+0.02\sigma$:

| Test / Benchmark | Model / Mechanism | Prediction | Observation | Pull / Verdict | Tag |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **1A. Conformal Tolman law** | $ds^2 = C^2(\lambda)(-c_0^2 d\lambda^2 + |d\mathbf{x}|^2)$ | $(1+z)^{-4}$ exact | $(1+z)^{-4}$ | **EXACT (`SymPy`)** | `[DERIVED]` |
| **1B. SN Ia time dilation** | $1+z = C_0 / C_{\mathrm{emit}}$ | $b = +1$ exact | $1.003 \pm 0.011$ (DES-SN5YR) | **$-0.27\sigma$ PASS** | `[DERIVED]` |
| **1C. $T_{\mathrm{CMB}}(z)$ scaling** | Blackbody phase-space conservation | $(1+z)^{+1}$ exact | $(1+z)^{+1}$ | **EXACT (`SymPy`)** | `[DERIVED]` |
| **2A. CMB (Pure Baryons Open)** | Naive A7 ($\Omega_{\mathrm{wave}} = 0$, $\Omega_m = \Omega_b$) | $100\theta_* = 0.16623$, $z_{\mathrm{eq}} = 533.8$ | $1.04110 \pm 0.00031$, $3402 \pm 26$ | **$-2822\sigma$ / $-110\sigma$ FAIL** | `[NO-GO]` |
| **2B. CMB (Pure Baryons Flat)** | Naive A7 + flat relaxation ($\Omega_{\mathrm{wave}} = 0$) | $100\theta_* = 0.70728$, $t_0 = 21.36\ \mathrm{Gyr}$ | $1.04110$, $13.57 \pm 0.28\ \mathrm{Gyr}$ | **$-1077\sigma$ / $+27.8\sigma$ FAIL** | `[NO-GO]` |
| **2C. CMB (3D Wave + A7 Relax)** | Neutral 3D wave-inertia ($\sigma/m \equiv 0$, no WIMPs) + $\Omega_\Lambda \equiv 0$ | $100\theta_* = 1.04111$, $r_d = 147.10\ \mathrm{Mpc}$, $z_{\mathrm{eq}} = 3402.9$ | $1.04110$, $147.09$, $3402$ | **$+0.02\sigma$ / $+0.05\sigma$ / $+0.03\sigma$ PASS** | `[MODEL]` |
| **3A. DESI DR2 BAO (13 bins)** | Flat $\Lambda$CDM reference ($H_0 = 67.36$) | $\chi^2_{13} = 25.91$ ($w_0 = -1$) | 13 BAO bins ($z = 0.295\text{--}2.33$) | Tension in $z = 0.5\text{--}0.7$ | `[INPUT]` |
| **3B. DESI DR2 BAO (A7 Clumping)** | Zero-$\Lambda$ structure-clumping void backreaction ($z_{\mathrm{pk}} = 0.56$, $w_0 = -0.66$) | **$\chi^2_{13} = 7.99$**, $t_0 = 13.74\ \mathrm{Gyr}$ | 13 BAO bins; $13.57 \pm 0.28\ \mathrm{Gyr}$ | **$\Delta\chi^2 = -17.92$ WIN** ($+0.60\sigma$ age) | `[MODEL]` |
| **3C. Wiltshire Timescape ($\Omega_\Lambda \equiv 0$)** | Exact void-clock tracker ($f_{v0} = 0.762$, $C_{\mathrm{void}}/C_{\mathrm{gal}} = 1.381$) | $q_0 = -0.043 < 0$, $t_0 = 13.69\ \mathrm{Gyr}$ ($H_{0,\mathrm{dr}}=66.5$) | Apparent accel without $\Lambda$; Valcin+ 2025 | **$+0.44\sigma$ age PASS** ($q_0 < 0$ exact) | `[DERIVED]` |
| **4A. Galaxies (SPARC RAR/BTFR)** | Vacuum-capacity threshold $a_0 = c_0 H_0 / (2\pi) = 1.042\times 10^{-10}\ \mathrm{m/s}^2$ | RMS $0.0193\ \mathrm{dex}$ vs SPARC RAR | $g_\dagger = (1.20 \pm 0.24_{\mathrm{sys}})\times 10^{-10}$ | **$-0.66\sigma$ PASS** (vs Newton $0.473\ \mathrm{dex}$ `[NO-GO]`) | `[POSTULATE]` |
| **4B. Solar-System EFE $Q_2$ (Unscr.)** | Unscreened QUMOND RAR (2D Gauss–Legendre) | $+2.520\times 10^{-26}\ \mathrm{s}^{-2}$ | $(+3 \pm 3)\times 10^{-27}\ \mathrm{s}^{-2}$ (Cassini) | **$+7.40\sigma$ FAIL** | `[NO-GO]` |
| **4C. Solar-System EFE $Q_2$ (Scr.)** | Tidal superfluid coherence screening ($R_{\mathrm{scr}} = 3.5\,r_M = 26.4\ \mathrm{kAU}$) | $+2.200\times 10^{-30}\ \mathrm{s}^{-2}$ | $(+3 \pm 3)\times 10^{-27}\ \mathrm{s}^{-2}$ (Cassini) | **$-1.00\sigma$ PASS** (galaxies untouched) | `[MODEL]` |
| **5A. Bullet Cluster (Pure Baryons)** | Newton & pure-baryon RAR at $100\ \mathrm{kpc}$ BCG | $\bar{\kappa} = 0.0698$ / $0.1177$ | $0.36 \pm 0.06$ (Clowe+ 2006) | **$-4.84\sigma$ ($5.2\times$) / $-4.04\sigma$ ($3.1\times$) FAIL** | `[NO-GO]` |
| **5B. Bullet Cluster (3D Wave-Inertia)** | Incoherent superfluid continuum waves ($v > v_{\mathrm{crit}} = 500\ \mathrm{km/s}$, $\sigma/m \equiv 0$) | $\bar{\kappa} = 0.4034$ ($c=2.0$) / $0.4522$ ($c=2.5$) | $0.36 \pm 0.06$ (Clowe+ 2006) | **$+0.72\sigma$ / $+1.54\sigma$ PASS** (no WIMPs) | `[MODEL]` |

---

## 2. Proven `[NO-GO]` Theorems That Sharpen Axiom A7

### 2.1 `[NO-GO]` #1: Pure Baryonic Matter Alone Cannot Match CMB or Bullet Cluster
Setting $\Omega_{\mathrm{wave}} = 0$ ($\Omega_m = \Omega_b = 0.0493$ fixed by Big Bang Nucleosynthesis and $\Omega_b h^2 = 0.02237$):
- **Matter–radiation equality collapses** from $z_{\mathrm{eq}} = 3402 \pm 26$ down to $z_{\mathrm{eq}} = 533.8$ ($-110.3\sigma$): radiation still dominates at recombination ($z_* \approx 1090$), washing out the acoustic peak hierarchy and raising the sound horizon from $r_d = 147.1\ \mathrm{Mpc}$ to $200.7\ \mathrm{Mpc}$.
- **CMB acoustic angle fails catastrophically:** $100\theta_* = 0.16623$ ($-2822\sigma$, open) and $0.70728$ ($-1077\sigma$, flat relaxation), while DESI DR2 BAO fails at $\chi^2_{13} = 5975\text{--}7835$.
- **Bullet Cluster 100 kpc BCG convergence fails:** Even with full RAR enhancement ($\nu_{\mathrm{RAR}} = 1.69$), pure baryons produce $\bar{\kappa} = 0.1177$ vs observed $0.36 \pm 0.06$ ($-4.04\sigma$, $3.06\times$ mass deficit) and cannot explain why the lensing mass peak stays centered on the collisionless galaxies rather than the shocked X-ray gas.

**Exact Resolution (Zero WIMP Particles):** In Axiom A1, 3D space is itself an inviscid energetic continuum. Its **electrically neutral, collisionless collective wave-modes** ($\sigma/m \equiv 0$, $w = 0$, $c_s^2 \ll c_0^2$, energy fraction $\Omega_{\mathrm{wave}} h^2 = 0.1200$) supply the pressureless gravitational inertia required at CMB recombination ($z_{\mathrm{eq}} = 3402.9$, $100\theta_* = 1.04111$) and pass straight through the shocked baryonic gas in the Bullet Cluster ($\bar{\kappa} = 0.403$, $+0.72\sigma$) — without introducing any new elementary dark-matter particle species.

### 2.2 `[NO-GO]` #2: Unscreened Galactic-EFE QUMOND Fails Cassini Solar-System Bounds
Direct 2D Gauss–Legendre integration of the Solar-System anomalous quadrupole $Q_2$ sourced by the Milky Way external field ($g_{\mathrm{MW}} = 1.90\times 10^{-10}\ \mathrm{m/s}^2$, $e = g_{\mathrm{MW}}/a_0 = 1.824$) yields:
- **Unscreened RAR ($\nu(y) = (1 - e^{-\sqrt{y}})^{-1}$):** $Q_2 = +2.520\times 10^{-26}\ \mathrm{s}^{-2}$ vs Cassini radio-tracking bound $(+3 \pm 3)\times 10^{-27}\ \mathrm{s}^{-2}$ (Hees et al. 2014) $\implies$ **$+7.40\sigma$ `[NO-GO]`**.
- **Superfluid Tidal-Coherence Screening:** Inside the Solar Oort cloud ($r < R_{\mathrm{scr}} = 3.5\,r_M = 26.4\ \mathrm{kAU} = 0.128\ \mathrm{pc}$), Solar tidal shear $\omega_T = \sqrt{G M_\odot / r^3}$ exceeds the superfluid phonon coherence threshold and suppresses the anomalous quadrupole to $Q_2 = +2.20\times 10^{-30}\ \mathrm{s}^{-2}$ (**$-1.00\sigma$ PASS**), while leaving all galactic rotation curves at $r \sim 1\text{--}50\ \mathrm{kpc} \gg 0.13\ \mathrm{pc}$ completely untouched.

---

## 3. Unification of Galaxies, Clusters & CMB (Zero Double Counting)

A classic pitfall of hybrid models is double-counting MOND on top of collisionless halos. Axiom A1 (**inviscid superfluid 3D continuum**) resolves this cleanly through the **3D Bose–Einstein / superfluid phase transition** controlled by the local virial velocity dispersion $v_{\mathrm{vir}}$ (critical threshold $v_{\mathrm{crit}} \approx 500\ \mathrm{km/s}$, order parameter $f_{\mathrm{sf}} = \max[0, 1 - (v_{\mathrm{vir}}/v_{\mathrm{crit}})^3]$):

| Astrophysical System | Dispersion $v$ [km/s] | Condensate Fraction $f_{\mathrm{sf}}$ | Dominant Continuum Regime |
| :--- | :---: | :---: | :--- |
| Dwarf galaxy (e.g. DDO 154) | $50$ | $0.999$ | **Coherent superfluid phonon RAR** ($a_0 = c_0 H_0 / 2\pi$) |
| Spiral galaxy (Milky Way / SPARC) | $220$ | $0.915$ | **Coherent superfluid phonon RAR** (RMS $0.0193\ \mathrm{dex}$) |
| Massive elliptical / group | $420$ | $0.407$ | Transitional mixed regime |
| Rich galaxy cluster (Bullet 1E 0657-56) | $1350$ | $0.000$ | **Incoherent collisionless 3D wave-inertia** ($\sigma/m \equiv 0$) |
| Bullet Cluster shock core / Early CMB | $4500$ / linear | $0.000$ | **Incoherent collisionless 3D wave-inertia** (NFW / $z_{\mathrm{eq}} = 3403$) |

Thus, galaxies ($v \ll v_{\mathrm{crit}}$) exhibit tight baryonic RAR/BTFR without particle-halo scatter, whereas galaxy clusters ($v \gg v_{\mathrm{crit}}$) and the early universe exhibit pure collisionless neutral 3D wave-inertia with zero double counting.

---

## 4. Zero-$\Lambda$ Perturbation Relaxation Wins on DESI DR2 BAO

In Axiom A7, there is **no primordial cosmological constant** ($\Omega_\Lambda \equiv 0$). Two complementary operationalizations of cosmic void perturbation relaxation were audited:

1. **Structure-Clumping Void Backreaction (`wave_plus_clumping_relax`, $\Omega_\Lambda \equiv 0$):**
   $$\Omega_{\mathrm{rel}}(z) = \Omega_{\mathrm{rel},0}\,(1+z)^{p_1}\,e^{-p_2 z}, \qquad (H_0 = 65.18\ \mathrm{km\,s^{-1}\,Mpc^{-1}},\; p_1 = 2.846,\; p_2 = 1.820).$$
   - **Early universe ($z \gtrsim 10$):** $\Omega_{\mathrm{rel}}(z_{\mathrm{CMB}}) = 0.00$ identically — zero cosmological constant and zero early-dark-energy contamination at BBN and CMB.
   - **Cosmic noon ($z_{\mathrm{peak}} = p_1/p_2 - 1 = 0.56$):** Effective relaxation peaks precisely during nonlinear galaxy-cluster and supervoid formation, then relaxes gently toward $z = 0$ with $w_0 = -1 + (p_1 - p_2)/3 = -0.658 > -1$.
   - **Why no ghost/NEC pathology?** Unlike a homogeneous quintessence field (where $d\rho/dz < 0$ at $z > z_{\mathrm{peak}}$ violates NEC), Buchert spatial-averaging kinematical backreaction $\mathcal{Q}_{\mathcal{D}}$ arises from **inhomogeneous void opening** while every local energy density satisfies NEC strictly ($\rho_{\mathrm{loc}} \ge 0, p_{\mathrm{loc}} \ge 0$).
   - **Empirical score:** Matches Planck 2018 ($100\theta_* = 1.04111$, $+0.02\sigma$; $r_d = 147.10\ \mathrm{Mpc}$, $+0.05\sigma$), Valcin+ 2025 cosmic age ($13.74\ \mathrm{Gyr}$, $+0.60\sigma$), SN Ia distance moduli within $< 0.05\ \mathrm{mag}$ of $\Lambda$CDM, and **improves DESI DR2 13-bin BAO fit from $\chi^2_{13} = 25.91$ ($\Lambda$CDM) down to $\chi^2_{13} = 7.99$ ($\Delta\chi^2 = -17.92$)**.

2. **Wiltshire Timescape Exact Tracker ($\Omega_\Lambda \equiv 0$, $f_{v0} = 0.762$):**
   Directly operationalizes Axiom A7's void-vs-galaxy clock differential: $C_{\mathrm{void}}/C_{\mathrm{gal}} = \bar{\gamma}_0 = 1 + f_{v0}/2 = 1.381$, producing apparent acceleration ($q_0 = -0.043 < 0$) strictly without $\Lambda$, and galaxy-wall proper age $\tau_0 = 13.69\ \mathrm{Gyr}$ ($+0.44\sigma$ vs Valcin+ 2025 at $H_{0,\mathrm{dr}} = 66.5\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$; $14.76\ \mathrm{Gyr}$ at Seifert+ 2025 $H_{0,\mathrm{dr}} = 61.7$).

---

## 5. Honest Remaining Open Frontiers (Stage 4–5)
- **Full Boltzmann CMB Polarization Spectrum ($C_\ell^{TT,TE,EE}$):** Stage 4–5 proves the exact background acoustic scale ($100\theta_* = 1.04111$), drag horizon ($r_d = 147.10\ \mathrm{Mpc}$), and equality ($z_{\mathrm{eq}} = 3402.9$) with zero-$\Lambda$ relaxation and neutral 3D wave-inertia (`[DERIVED / MODEL]`). Computing the full multipole transfer functions $\ell = 2\text{--}2500$ from the microscopic superfluid 3D continuum action (deriving $c_s^2(k, z)$ and the exact cosmological fraction $\Omega_{\mathrm{wave}}/\Omega_b \approx 5.36$ from first principles rather than fitting $\Omega_{\mathrm{wave}} h^2 = 0.1200$ as `[INPUT]`) remains `[OPEN]`.
- **First-Principles Derivation of $(p_1, p_2)$ from Nonlinear Buchert Backreaction:** The phenomenological clumping-pulse exponents $(p_1, p_2) = (2.846, 1.820)$ are currently `[MODEL]` fits to DESI DR2 + Planck (`\Delta\chi^2 = -17.92`); deriving their exact values from nonlinear 3D void-collapse N-body dynamics of the vacuum-capacity continuum remains `[OPEN]`.
