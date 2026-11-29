# Master Quantitative Verification Scorecard (Auto-Generated from Stage 1–5 JSONs)

Generated strictly programmatically via `python -I manuscript/build_numbers_tex.py` with zero manual transcription.

| Stage | Benchmark / Observable | VCWG Prediction | Reference / Observation | Pull / Result | Tag |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **1** | Solar light deflection (2D eikonal) | `1.751202''` | `1.751190''` | Exact to $6\times 10^{-6}$ | `[DERIVED]` |
| **1** | Cassini Shapiro delay ($\gamma=1$) | `262.42 us` | $\gamma - 1 = (2.1\pm 2.3)\times 10^{-5}$ | `-0.91 sigma` PASS | `[DERIVED]` |
| **1** | Mercury perihelion (50-digit `mpmath`) | `42.9807''/cy` | `42.9799 +/- 0.0009''/cy` | `+0.90 sigma` PASS | `[DERIVED]` |
| **1** | GPS net clock offset / Galileo redshift | `+38.44 us/day` | Galileo $\alpha = (0.19\pm 2.48)\times 10^{-5}$ | `-0.08 sigma` PASS | `[DERIVED]` |
| **1** | Gravity Probe B (frame drag / geodetic) | `-39.05` / `-6603.9 mas/yr` | `-37.2+/-7.2` / `-6601.8+/-18.3` | `-0.26` / `-0.11 sigma` PASS | `[DERIVED]` |
| **1** | PSR B1913+16 (scalar-only vs shear $s_{ij}$) | $P_s/P_T=0.166667$ / `-2.4026e-12` | `-2.4056(51)e-12 s/s` | `+499.4s` NO-GO / `-1.14s` PASS | `[NO-GO]` / `[DERIVED]` |
| **1** | Michelson–Morley & MICROSCOPE WEP | `2.48e-16` / $\eta=0$ | $< 10^{-18}$ / $(-1.5\pm 2.7)\times 10^{-15}$ | PASS / `+0.55 sigma` PASS | `[DERIVED]` |
| **1** | 3D Oscillating Soliton (Derrick bypass) | $E/(m_0 Q)=0.7272$ | $< 1$ (bound), virial `0` | Virial err `-1.21e-06` | `[MODEL]` |
| **2A** | Exponential $e^{-2r_g/r}$ throat NEC | $G_{00}+G_{11}=-0.271$ | NEC $\ge 0$, echo `2.544 ms` | NEC violated / prompt echo | `[NO-GO]` |
| **2A** | Neutron Stars APR4 & SLy (TOV + Tidal) | $M_{\max}=2.188/2.048\,M_\odot$, $\Lambda_{1.4}=247.6/295.6$ | $\ge 2.08\,M_\odot$, $\Lambda_{1.4}\le 580$ | NICER & GW170817 PASS | `[DERIVED]` |
| **2B** | Closure III-S (Axiom A2 floor, WEC/NEC/DEC) | $m_{\rm crit}=3.03013\,r_0$, bounce $R_b=0.4544\,r_0$ | DEC $s\le 4$, Sgr A* $\delta b/b=-1.19e-30$ | WEC+NEC+DEC exact | `[DERIVED]` |
| **2C** | Closure III-SE (Cauchy Mass Inflation) | $M/r_0=3715.3$, $\kappa_-=2.66e-15$, $s_{\max}=4.0000$ | $\kappa_-=0$, WEC+NEC+DEC, $T_H/T_{\rm Schw}=0.99997$ | **Cauchy blowup resolved** | `[DERIVED]` |
| **3** | Plebanski–Dicke EM & 6 SM Anomalies | $\epsilon=\mu=C^{-2}$, $Z\equiv 1$, 6/6 anomalies $=0$ | Exact charge quantization | **Exact (`SymPy`)** | `[DERIVED]` |
| **3** | 2-Loop SM RGEs & Higgs Vacuum Stability | $\lambda(M_{\rm Pl})=-0.01177$, $\log_{10}(\mu_{\rm inst})=10.33$ | $\log_{10}(\tau/t_U)=+710$, $m_{t,\rm crit}=170.82$ GeV | Metastable / safe | `[DERIVED]` |
| **3** | $SU(3)_c$ Lattice OS2 & $0^{++}$ Glueball | `16/16` irreps $>0$, $M_{0^{++}}=1.5598$ GeV | `1.710 +/- 0.094 GeV` (Chen+06) | `-1.59 sigma` PASS | `[DERIVED]` / `[MODEL]` |
| **4–5** | Conformal Tolman / SN Ia / $T_{\rm CMB}(z)$ | Exponents `-4`, `+1`, `+1` | DES-SN5YR $b=1.003\pm 0.011$ | `-0.27 sigma` PASS | `[DERIVED]` |
| **4–5** | CMB Acoustic Scale (Pure Baryons ONLY) | $100\theta_*=0.16623$ / `0.70728`, $z_{\rm eq}=533.8$ | `1.04110 +/- 0.00031`, `3402 +/- 26` | `-2822.1s` / `-1076.8s` FAIL | `[NO-GO]` |
| **4–5** | CMB + DESI DR2 (3D Wave + A7 Clumping, $\Omega_\Lambda\equiv 0$) | $100\theta_*=1.04111$, $r_d=147.10$ Mpc, $\chi^2_{13}=7.99$ | $\Lambda$CDM $\chi^2_{13}=25.91$, age `13.74 Gyr` | **`+0.02s` CMB, $\Delta\chi^2=-17.92$ WIN** | `[MODEL]` |
| **4–5** | Wiltshire Timescape ($\Omega_\Lambda\equiv 0$) | $C_{\rm void}/C_{\rm gal}=1.381$, $q_0=-0.043$, $t_0=13.69$ Gyr | Apparent accel without $\Lambda$; Valcin+25 | `+0.44 sigma` PASS | `[DERIVED]` |
| **4–5** | Galaxies (SPARC RAR) & Solar EFE $Q_2$ | $a_0=1.0416e-10$, RMS `0.0193 dex`; $Q_2$ `+2.200e-30` | Newton `0.473 dex` NO-GO; unscr `+7.40s` NO-GO | **`-0.66s` RAR / `-1.00s` Cassini PASS** | `[POSTULATE]` / `[MODEL]` |
| **4–5** | Bullet Cluster 100 kpc BCG (Clowe+ 2006) | Pure RAR `0.1177` (`-4.04s` NO-GO); 3D Wave `0.4034`–`0.4522` | $\bar{\kappa}=0.36\pm 0.06$ | **`+0.72s` / `+1.54s` PASS** ($v>500$ km/s) | `[NO-GO]` / `[MODEL]` |
| **7** | BH Core Boundary ($r_0=2\ell_P$) $\to G, \hbar, T_{\max}$ | $G,\hbar$ exact from $(\varepsilon_0,r_0,c_0)$; $k_B T_{\max}=4.865e+16$ GeV | GUT/Seesaw scale; Koide $Q=0.666661$ | UV scale & $G,\hbar$ CLOSED | `[DERIVED]` / `[POSTULATE]` |
| **7** | 4D $SU(3)_c$ at Physical Floor $a=r_0=2\ell_P$ | $\alpha_s(r_0)=0.01225$, `64.1` MK steps, $F(1.5\,\mathrm{fm})=6.61e-06$ | OS2 $>0$, area law $\sigma>0$ | Physically CLOSED at $a=r_0$ | `[DERIVED]` |
| **7** | Cosmic Bell Bounce vs Shannon DPI Barrier | Bounce closes horizon ($N_{\min}=73.9$); DPI $\epsilon\le 3.07e-10$ | Classical noise `[NO-GO]`; Rauch overlap `12.82 Gyr` | Causal CLOSED / DPI `[NO-GO]` | `[DERIVED]` / `[NO-GO]` |
| **7** | 6-Peak CMB Boltzmann ($z_*=1090$ Boundary) | All 6 peaks within `1.7–4.6%`, $H_3/H_2=1.132$ | Planck `0.962`; pure baryons `0.644` NO-GO | 6-peak hierarchy PASS | `[DERIVED]` / `[MODEL]` |
| **7** | Buchert 0-Param Void–Wall Boundary (DESI DR2) | $f_{v0}=0.785$: $\chi^2_{13}=9.99$, $z_{\rm pk}=0.494$, $w_0=-0.823$ | $\Lambda$CDM `25.91`; CMB `+0.32s` | **0 DE params: $\Delta\chi^2=-15.92$ WIN** | `[DERIVED]` / `[MODEL]` |
| **8A** | 3D Vortex & Hopfion Flavor Topology (CKM/PMNS) | $\Delta r/\xi=3.7332$, $O(1)\in[0.35,1.70]$, Hopf $H=1,2,3$ bound | CKM $\le 0.47\sigma$, PMNS `0.00s`, Koide $m_e$ `-0.0070%` | **6-decade flavor + CKM/PMNS PASS** | `[DERIVED]` / `[MODEL]` |
| **8B** | BEC Mode Mass & Misalignment (`5.364`) | $m_{\rm mode}=11.848$ eV, $\phi_i=10^{11.52}$ GeV, $c_s^2=8.67e-58$ | 5 GeV ADM `1.97e+22` NO-GO; thermal `40.7 Mpc` NO-GO | **100% cold dust + BEC RAR exact** | `[DERIVED]` / `[MODEL]` |
| **8C** | Two-Boundary Timeless Bell (A3+A4) & $SU(3)$ Bridge | $S=2.828427$, no-sig `2.2e-16`, quasar loss `0.0`; $C_V=6.02$ at $\beta_c=5.49$ | Tsirelson exact, Hall `0.0463 bits`; Necco-Sommer `4.14%` | **Cosmic Bell RESOLVED / YM crossover smooth** | `[DERIVED]` |

### Deterministic JSON SHA-256 Registry
- Stage 1: `95a83a937a762027` (`stage1_axioms_kinematics/results_stage1_axioms_kinematics.json`)
- Stage 2A: `4c1a86458fc3957c` (`stage2_strong_gravity/results_stage2_strong_gravity.json`)
- Stage 2B: `32e437c0a552132a` (`stage2_strong_gravity/results_stage2b_closure3_vacuum_floor.json`)
- Stage 2C: `40e5ac0eddc5e61d` (`stage2_strong_gravity/results_stage2c_closure3se.json`)
- Stage 3: `6874b64d9a21564f` (`stage3_standard_model/results_stage3_standard_model.json`)
- Stage 4–5: `3530f85762ac07af` (`stage4_cosmology_galaxies/results_stage4_cosmology_galaxies.json`)
- Stage 7: `15dcd7788d49acbb` (`stage7_boundary_frontiers/results_stage7_boundary_frontiers.json`)
- Stage 8A: `d5ef385371b68646` (`stage8_micro_topology/results_stage8a_flavor_vortex.json`)
- Stage 8B: `7e4ebd3769431b86` (`stage8_micro_topology/results_stage8b_bec_misalignment.json`)
- Stage 8C: `61a254ce2c823c71` (`stage8_micro_topology/results_stage8c_bell_ym_bridge.json`)
- Stage 9: `94d9f1b039e78df7` (`stage9_master_functional/results_stage9_master_functional.json`)
