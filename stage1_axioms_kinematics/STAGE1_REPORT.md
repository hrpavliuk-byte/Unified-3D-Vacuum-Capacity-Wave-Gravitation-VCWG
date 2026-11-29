# Stage 1 Verification Report: Axioms, Timeless 3D Refraction, Weak-Field Gravity, Soliton Mass & No-Go Audits

**Framework:** Smooth 3D Vacuum-Capacity Wave Gravitation & Unified Continuum (`Axioms v1.0`)  
**Author:** H. Pavliuk (Independent Researcher, ORCID: `0009-0000-0899-3463`)  
**Verification Engine:** `verify_stage1_axioms_kinematics.py` (`python -I`, `Python 3.15.2`, `NumPy 2.5.4`, `SciPy 1.18.1`, `SymPy 1.14.0`)  
**Deterministic Data Artifact:** `results_stage1_axioms_kinematics.json` (`sha256[:16] = 95a83a937a762027`)  
**Diagnostic Figure:** `fig_stage1_axioms_kinematics.png`

---

## 1. Summary Scorecard (All 7 Independent Tests)

| # | Test / Physical Law | Prediction (VCWG v1.0) | Reference / Observation | Pull / Residual | Epistemic Tag |
| :-: | :--- | :--- | :--- | :---: | :---: |
| **1a** | Timeless $\lambda$-reparametrization invariance | Exact identity | $\delta_{\mathrm{reparam}} S \equiv 0$ | `0` (SymPy) | `[DERIVED]` |
| **1b** | PPN $(\gamma, \beta)$ for `exp` ($e^{-2u}$) & `iso` closures | $\gamma = 1, \beta = 1$ | Exact weak-field GR | `0` (SymPy) | `[DERIVED]` |
| **1c** | Slow wave-packet refraction $\to$ Newton $1/r^2$ | $\mathbf{a} = -c_0^2\nabla\ln C$ | $-\frac{GM}{r^2}\hat{\mathbf{r}} e^{-u}$ | `0` (SymPy) | `[DERIVED]` |
| **1d** | Inviscid swirl curl $\frac{1}{2}\nabla\times\mathbf{v}_d$ & $\nabla\cdot\mathbf{v}_d$ | Exact $\mathbf{\Omega}_{\mathrm{LT}}$, $\nabla\cdot\mathbf{v}_d = 0$ | GR Lense–Thirring | `[0,0,0]` / `0` | `[DERIVED]` |
| **2a** | Solar limb light deflection (exact 2D eikonal ODE) | `1.751202''` (`exp`) / `1.751201''` (`iso`) | $4GM/(R_\odot c_0^2) = 1.751190''$ | `+6.9e-6` (2PN) | `[DERIVED]` |
| **2b** | Cassini round-trip Shapiro delay ($b = 1.6\,R_\odot$) | `262.42 μs`, $\gamma = 1.0$ | $\gamma - 1 = (2.1\pm 2.3)\times 10^{-5}$ (Bertotti+ 2003) | **`-0.91σ`** | `[DERIVED]` |
| **2c** | Mercury perihelion precession (50-digit exact integral) | `42.9807''/cy` (`exp` & `iso`) | `42.9799 ± 0.0009''/cy` (Park+ 2017) | **`+0.90σ`** | `[DERIVED]` |
| **2d** | GPS clock rate & Galileo redshift $\alpha$ | `+38.44 μs/day` (`+45.65` grav, `-7.21` kin); $\alpha = 0$ | $\alpha = (0.19 \pm 2.48)\times 10^{-5}$ (Delva+ 2018) | **`-0.08σ`** | `[DERIVED]` |
| **3a** | Gravity Probe B frame dragging (inviscid swirl $\mathbf{v}_d$) | `-39.05 mas/yr` | `-37.2 ± 7.2 mas/yr` (Everitt+ 2011) | **`-0.26σ`** | `[DERIVED]` |
| **3b** | Gravity Probe B geodetic precession | `-6603.9 mas/yr` | `-6601.8 ± 18.3 mas/yr` (Everitt+ 2011) | **`-0.11σ`** | `[DERIVED]` |
| **4a** | Scalar-only GW radiation vs directional shear $s_{ij}$ | $P_{\rm s}/P_{\rm T} = 0.1666666667$; polar $= 0$ | Exact $1/6$ (`+499.4σ` pulsar fail!) | **`[NO-GO]`** | `[NO-GO]` |
| **4b** | Hulse–Taylor PSR B1913+16 $\dot{P}_b$ (shear $s_{ij}$) | `-2.4026e-12 s/s`, $c_T/c_0 = 1$ | `-2.398 ± 0.004e-12 s/s` (Weisberg & Huang 2016) | **`-1.14σ`** | `[DERIVED]` |
| **5a** | Michelson–Morley light clock (rigid vs contracted A5) | Rigid: `7.61e-7` (`[NO-GO]`); A5: `2.48e-16` | `< 1.0e-18` (Nagel+ 2015) | **`PASS` (exact 0)** | `[DERIVED]` |
| **5b** | Weak Equivalence Principle (universal $C, \mathbf{v}_d$) | $\eta_{\mathrm{EP}} \equiv 0$ | `(-1.5 ± 2.75)e-15` (Touboul+ 2022) | **`+0.55σ`** | `[DERIVED]` |
| **6** | 3D self-trapped oscillating soliton (bypassing Derrick) | $f_0 = 1.2842$, $E/(m_0 Q) = 0.7272 < 1$ | Bound 3D mass core; virial err `-1.21e-6` | **`PASS`** | `[MODEL]` |
| **7a** | Bell CHSH: local+SI vs pre-overlapping 3D field (A6) | Local+SI: `2.0000` (`[NO-GO]`); Hall A6: `2.828427` | `2.42±0.20` (Delft), `2.0747±0.0033` (ETH) | $I = 0.0463\ \mathrm{bits}$ | `[NO-GO / OPEN]` |
| **7b** | Lehmann–OS2 reflection positivity (Hankel matrix) | 2-deriv (`-2.0e-16`), discrete (`-1.7e-17`) PASS; $e^{-p^2}$ (`-5.2e-2`), $e^{-p^4}$ (`-8.5e-2`) FAIL | Exact positive semi-definiteness $\lambda_{\min} \ge 0$ | **`PASS` / `[NO-GO]`** | `[DERIVED / NO-GO]` |

---

## 2. Key Physical Findings & Honest Limitations Established at Stage 1

1. **Exact Weak-Field Equivalence Without Matrices:** All weak-field precision gravity tests (light deflection, Cassini Shapiro delay, Mercury perihelion precession, Galileo/GPS clocks, Gravity Probe B frame dragging and geodetic precession, Hulse–Taylor binary pulsar, GW170817 $c_T = c_0$, Michelson–Morley, and MICROSCOPE WEP) are satisfied within $\le 1.14\sigma$ by the three purely 3D continuum responses $(C, \mathbf{v}_d, s_{ij})$ with **zero** fundamental matrix algebra.
2. **Three Proven Structural `[NO-GO]` Boundaries:**
   - **Scalar-Only Gravity No-Go:** Dropping directional shear $s_{ij}$ reduces quadrupole radiation by an exact factor of $6$ (falsified at `+499.4σ` on PSR B1913+16) and predicts zero polar-axis emission (falsified by face-on LIGO detections).
   - **Rigid-Arm Medium No-Go:** Without physical Lorentz contraction of matter waves in the same 3D continuum (Axiom A5), Earth's motion through the CMB frame induces `7.61e-7` light-clock anisotropy (`7.6e11×` over Nagel+ 2015).
   - **Continuum Analytic UV Regulator No-Go:** Any continuum propagator decaying faster than $1/p^2$ (both Gaussian $e^{-p^2/\Lambda^2}$ and quartic $e^{-p^4/\Lambda^4}$) violates finite-cutoff OS2 reflection positivity at the `5%–9%` level, confirming why the continuum action must remain strictly 2-derivative (or UV-completed by a positive transfer matrix).
3. **Bell Pre-Overlap Audit (`Axiom A6`):** Subluminal ($v \le c_0$) interactions obeying statistical independence are bounded by $S \le 2.000$ (`[NO-GO]`). Relaxing statistical independence via pre-overlapping 3D fields of particles 1, 2, and detector 3 reaches $S = 2\sqrt{2}$ with only `0.0463 bits/pair` mutual information (Hall 2010), at the explicit cost of requiring past-light-cone field coherence across $\ge 7.78\ \mathrm{Gyr}$ in Cosmic Bell tests (Rauch+ 2018, flagged `[OPEN]`).
4. **Registered Open Inputs for Stage 2:** The two weak-field-degenerate vacuum-depletion closures — exponential $\varepsilon_{\mathrm{vac}}/\varepsilon_0 = e^{-2u}$ vs. isotropic Schwarzschild $\left(\frac{1-u/2}{1+u/2}\right)^2$ (plus regular core saturation at $\varepsilon_{\mathrm{vac}} \to \varepsilon_{\mathrm{floor}} > 0$) — are indistinguishable in the Solar System, but **diverge sharply in strong fields (black hole shadow radii, photon spheres, and QNM ringdown)**, which is the exact target of **Stage 2**.
