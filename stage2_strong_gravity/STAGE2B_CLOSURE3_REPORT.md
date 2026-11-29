# Stage 2B Deep Report: First-Principles Derivation & Stress-Test of Closure III-S (Saturated 3D Vacuum-Floor Black Hole)

**Framework:** Smooth 3D Vacuum-Capacity Wave Gravitation & Unified Continuum (`Axioms A1–A2`)  
**Author:** H. Pavliuk (Independent Researcher, ORCID: `0009-0000-0899-3463`)  
**Verification Engine:** `verify_stage2b_closure3_vacuum_floor.py` (`python -I`, `Python 3.15.2`, `NumPy 2.5.4`, `SciPy 1.18.1`, `SymPy 1.14.0`)  
**Deterministic Data Artifact:** `results_stage2b_closure3_vacuum_floor.json` (`sha256[:16] = 32e437c0a552132a`)  
**Diagnostic Figure:** `fig_stage2b_closure3_vacuum_floor.png`

---

## 1. Derivation of Closure III-S Directly from Axioms A1–A2 `[DERIVED]`

In Axiom A1–A2, smooth 3D space holds a finite baseline free vacuum energy density $\varepsilon_0 > 0$, which matter depletes locally to $\varepsilon_{\mathrm{vac}}(R) = \varepsilon_0 - \rho_{\mathrm{eff}}(R) \in [0, \varepsilon_0]$.

1. **Derivation of Core Scale $r_0(\varepsilon_0)$:** Since $\varepsilon_{\mathrm{vac}} \ge 0$, the bound energy density cannot exceed $\rho_{\mathrm{eff}}(0) = \varepsilon_0$. Integrating $M(R) = \frac{4\pi}{c_0^2}\int_0^R \rho_{\mathrm{eff}}(r) r^2 dr$ near $R \to 0$ yields $f(R) = 1 - \frac{8\pi G\varepsilon_0}{3 c_0^4} R^2 + O(R^4) \equiv 1 - R^2/r_0^2$, uniquely fixing the core scale:
   $$r_0 \equiv \sqrt{\frac{3 c_0^4}{8\pi G \varepsilon_0}} \qquad \left(r_0(\varepsilon_P) = \sqrt{\frac{3}{8\pi}}\,\ell_P = 0.34549\,\ell_P;\quad r_0 = 2\ell_P \iff \varepsilon_0 = 0.02984\,\varepsilon_P\right).$$
2. **Exact Energy-Condition Selection Theorem (Why Hayward & Dymnikova Fail DEC):** For any static depleted-vacuum profile with $g_{tt}g_{rr} = -1$, covariant conservation fixes $p_r = -\rho_{\mathrm{eff}}$ and $p_\perp = -\rho_{\mathrm{eff}} - \frac{R}{2}\rho_{\mathrm{eff}}'$. Defining the logarithmic slope $s(R) \equiv -R\,\rho_{\mathrm{eff}}'/\rho_{\mathrm{eff}}$:
   - **WEC & NEC** hold everywhere $\iff s(R) \ge 0$;
   - **DEC** ($|p_\perp| \le \rho_{\mathrm{eff}}$, causal tangential stress) holds everywhere $\iff 0 \le s(R) \le 4$;
   - **Finite total mass** requires $\lim_{R\to\infty} s(R) > 3$.
   Thus **$3 < \sup s(R) \le 4$** is mandatory! Saturating the exterior 3D field energy density $\rho_{\mathrm{field}} \propto |\nabla u|^2 \propto 1/R^4$ ($s \to 4$) at the finite ceiling $\varepsilon_0$ yields **Closure III-S**:
   $$\rho_{\mathrm{eff}}(R) = \frac{\varepsilon_0}{\left(1 + R^2 / R_*^2\right)^2}, \qquad R_* = \left(\frac{8}{3\pi} r_g r_0^2\right)^{1/3}, \qquad f(R) = 1 - \frac{4 r_g}{\pi R}\!\left[\arctan\!\left(\frac{R}{R_*}\right) - \frac{R/R_*}{1 + (R/R_*)^2}\right].$$

---

## 2. Head-to-Head Comparison Against Hayward (2006) & Dymnikova (1992)

| Property | **Closure III-S (Axiom A2)** | Hayward (2006) | Dymnikova (1992) | Tag |
| :--- | :--- | :--- | :--- | :---: |
| **WEC & NEC** | **PASS everywhere** | PASS everywhere | PASS everywhere | `[DERIVED]` |
| **DEC ($|p_\perp| \le \rho_{\mathrm{eff}}$)** | **PASS everywhere** ($\sup s = 4.0$) | **FAIL** for $R > 1.260\,R_*$ ($\sup s = 6$) | **FAIL** for $R > 1.101\,R_*$ ($\sup s = \infty$) | `[DERIVED]` |
| **SEC ($\rho + p_r + 2 p_\perp \ge 0$)** | Holds for $R \ge R_*$; repulsive core $R < R_*$ | Repulsive core | Repulsive core | `[DERIVED]` |
| **Core Kretschmann $K(0)$** | Exact $24 / r_0^4 < \infty$ | Exact $24 / r_0^4 < \infty$ | Exact $24 / r_0^4 < \infty$ | `[DERIVED]` |
| **Critical horizon mass $m_{\mathrm{crit}} = r_g/r_0$** | **`3.03013`** ($6.060\,M_P$ at $r_0=2\ell_P$) | `1.29904` | `0.87879` | `[DERIVED]` |
| **Peak Hawking temp $T_{\max}/(\hbar c_0/k_B r_0)$** | **`0.00797`** at $m = 3.74$ ($T_H \to 0$ at $m_{\mathrm{crit}}$) | `0.01768` at $m = 1.69$ | `0.03181` at $m = 1.15$ | `[DERIVED]` |
| **Sgr A\* shadow shift at $r_0 = 2\ell_P$** | **`-1.19e-30`** (RN-like $1/R^2$ tail, 100% EHT safe) | `-1.92e-90` | `0.00` (exponentially suppressed) | `[DERIVED]` |
| **Extremal shadow shift ($m \to m_{\mathrm{crit}}$)** | `-27.79%` (ruled out if $r_0 \sim r_g$) | `-5.37%` | `-0.00%` | `[DERIVED]` |
| **Cauchy surface gravity $\kappa_- r_0$ ($m=200$)** | `0.9415` ($\tau_{\mathrm{MI}} = 2.12\,t_P$ `[OPEN]`) | `0.9950` ($\tau_{\mathrm{MI}} = 2.01\,t_P$) | `0.9975` ($\tau_{\mathrm{MI}} = 2.01\,t_P$) | `[DERIVED / OPEN]` |

---

## 3. Geodesic Completeness & Honest Open Cauchy-Horizon Problem

1. **Geodesic Bounce & Finite Tidal Stress (`[DERIVED]`):** A radial observer released from rest at $R = 10\,r_g$ ($m = 10\,r_0$) passes smoothly through $R_+ = 16.968\,r_0$ and $R_- = 1.196\,r_0$ and **bounces smoothly inside the depleted core at $R_b = 0.4544\,r_0$** (proper time $\tau = 367.54\,r_0/c_0$ vs. Schwarzschild singular crash at $351.24$), with strictly bounded tidal acceleration in $[-0.332, +0.686]\,r_0^{-2}$ (energy conservation error `1.2e-11`).
2. **Honest Cauchy-Horizon Mass-Inflation Audit (`[OPEN]`):** Like every static two-horizon regular black hole (Carballo-Rubio et al. 2022), Closure III-S has inner surface gravity $\kappa_- r_0 \to 1$ ($\tau_{\mathrm{MI}} \approx 2.1\,t_P$ at $r_0 = 2\ell_P$), signaling exponential perturbation growth at $R_-$. We verified topologically and numerically that suppressing exponential mass inflation statically ($\kappa_- \equiv 0$, verified `2.37e-13`) while preserving a positive de Sitter core $f(0) = +1$ requires an **odd-order degenerate inner root $(R - R_-)^3$** (`D_min = 8.658 > 0`). Determining whether dynamical vacuum saturation halts mass inflation at $\rho_{\mathrm{eff}} \le \varepsilon_0$ or drives a dynamical bounce remains an honest `[OPEN]` strong-field quantum gravity problem.
