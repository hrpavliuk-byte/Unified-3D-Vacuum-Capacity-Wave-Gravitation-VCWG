# Stage 2 Verification Report: Strong Gravity — Black Hole Closures, EHT Shadows, QNMs, Echoes, Kerr Swirl & Neutron Stars

**Framework:** Smooth 3D Vacuum-Capacity Wave Gravitation & Unified Continuum (`Axioms v1.0`)  
**Author:** H. Pavliuk (Independent Researcher, ORCID: `0009-0000-0899-3463`)  
**Verification Engine:** `verify_stage2_strong_gravity.py` (`python -I`, `Python 3.15.2`, `NumPy 2.5.4`, `SciPy 1.18.1`, `SymPy 1.14.0`)  
**Deterministic Data Artifact:** `results_stage2_strong_gravity.json` (`sha256[:16] = 4c1a86458fc3957c`)  
**Diagnostic Figure:** `fig_stage2_strong_gravity.png`

---

## 1. Strong-Field Discrimination Between Three Vacuum-Depletion Closures

All three vacuum-depletion closures ($\varepsilon_{\mathrm{vac}}/\varepsilon_0 = C^2$) are identical in weak fields (Stage 1: $\gamma = 1, \beta = 1$), but diverge sharply in strong gravity:

| Observable / Property | Closure I: Classical Schwarzschild | Closure II: Pure Exponential ($e^{-2 r_g/r}$) | Closure III: Regular Vacuum-Floor BH ($r_0$) | Tag |
| :--- | :--- | :--- | :--- | :---: |
| **Curvature at core** | $K = 48 r_g^2/R^6 \to \infty$ (`SINGULAR`) | Finite everywhere: $K_{\max} = 0.7326\,r_g^{-4}$ at $r = 0.442\,r_g$, $K(0^+) = 0$ | Finite de Sitter core: $K(0) = 24/r_0^4 < \infty$ | `[DERIVED]` |
| **Horizon / Throat structure** | Event horizon at $R = 2 r_g$ ($C=0$) | **NO horizon**: traversable wormhole throat at $r = r_g$, $R_{\min} = e\,r_g = 2.7183\,r_g$, $C = e^{-1} = 0.3679$ | True outer horizon $R_+$ for $r_g \ge \frac{3\sqrt{3}}{4} r_0 = 1.2990\,r_0$ | `[DERIVED]` |
| **Null Energy Condition (NEC)** | Vacuum ($G_{\mu\nu} = 0$) | **VIOLATES NEC**: $G_{00}+G_{11} = -2 r_g^2 e^{-2r_g/r}/r^4 < 0$ (`-0.2707` at throat) | Regular core stress saturates at $r_0$ (`[MODEL]`) | `[DERIVED / NO-GO]` |
| **Shadow radius $b_{\mathrm{sh}}/r_g$ (analytic / 2D ray-traced)** | `5.196152 / 5.196152` ($3\sqrt{3}$) | `5.436564 / 5.436564` ($2e$, **`+4.627%`**) | Planck $r_0=2\ell_P$: `-1.92e-90`; extremal $r_0=0.76 r_g$: `4.9259` (`-5.20%`) | `[DERIVED]` |
| **EHT Sgr A\* VLTI / Keck / M87\* pulls** | `+0.44σ` / `+0.89σ` / `+0.06σ` | `+0.96σ` / `+1.40σ` / `+0.33σ` *(testable by ngEHT at ~1%!)* | Identical to GR for Planckian $r_0$ | `[DERIVED]` |
| **$\ell=2$ scalar QNM $M\omega$ (3rd-order WKB)** | `0.48321 - 0.09680i` (axial: `0.37316 - 0.08922i`, `0.14%/0.29%` vs Leaver) | `0.46361 - 0.09238i` (`Re -4.06%`, `Im -4.57%`) | Planck $r_0$: identical to GR; extremal $r_0=0.75 r_g$ axial: `0.38834 - 0.07753i` (`Re +4.07%`, `Im -13.1%`) | `[DERIVED]` |
| **Echo cavity delay (GW150914, $62\,M_\odot$)** | None (pure absorbing horizon) | **`2.544 ms`** ($\Delta r_* = 4.166\,r_g$ — **overlaps prompt ringdown!**) | Planck floor $r_0=2\ell_P$: **`225.08 ms`** (`30 M_sun: 108.05 ms`, `Sgr A*: 4.86 hr`) | `[DERIVED / MODEL]` |

---

## 2. Strong-Field Swirl (Kerr Ergosphere) & Neutron Stars (TOV + Tidal Love $k_2$)

1. **Strong Inviscid Swirl (`Axiom A2 + A4`):**
   - Exact prograde / retrograde ISCO verified from $a_* = 0$ (`6.0000 r_g`) to extremal $a_* = 1$ (`1.0000 r_g` / `9.0000 r_g`).
   - Equatorial ergosphere boundary ($|\mathbf{v}_d| = c_{\mathrm{loc}}$) stays at $R_{\mathrm{ergo}} = 2 r_g$ while the horizon shrinks to $R_+ = r_g(1 + \sqrt{1 - a_*^2})$.
   - Maximum Penrose rotational energy extraction from the 3D swirl equals $1 - 1/\sqrt{2} = \mathbf{29.2893\%}$ (`[DERIVED]`).
2. **Relativistic Neutron Stars (Exact Read+ 2009 Piecewise Polytropes with SLy4 Crust vs NICER & GW170817):**
   - **`SLy + crust`:** $M_{\max} = 2.048\,M_\odot$ (`-0.45σ` vs PSR J0740 mass `2.08 ± 0.07`), $R_{1.4} = 11.71\ \mathrm{km}$, $\Lambda_{1.4} = 295.6 \le 580$ (**PASS GW170817**), pulls: J0030 `-0.82σ`, J0437 `+0.35σ`.
   - **`APR4 + crust`:** $M_{\max} = 2.188\,M_\odot$, $R_{1.4} = 11.32\ \mathrm{km}$, $\Lambda_{1.4} = 247.6 \le 580$ (**PASS GW170817**), $R_{2.073} = 10.70\ \mathrm{km}$, pulls: J0030 `-1.16σ`, J0437 `-0.07σ`, J0740 Riley+21 `-1.73σ` / Salmi+24 `-2.04σ`.
   - Both maximum compactnesses ($0.303$ and $0.326$) lie cleanly below the exact Buchdahl limit $4/9 = 0.4444$.

---

## 3. Crucial Scientific Verdict from Stage 2 (`FOR AUTHOR`)

- **Closure II (Pure Exponential $\varepsilon_{\mathrm{vac}}/\varepsilon_0 = e^{-2r_g/r}$)** is mathematically non-singular and passes current EHT Sgr A\* shadows within `1.4σ`, **BUT** Stage 2 exposes two severe physical red flags:
  1. It is a **horizonless wormhole throat** ($R_{\min} = e\,r_g$, $C = 0.368$) that **violates the Null Energy Condition** ($G_{00} + G_{11} = -2 r_g^2 e^{-2r_g/r}/r^4 < 0$);
  2. It predicts a **prompt throat echo at `2.54 ms`** for GW150914 (directly overlapping the `~4 ms` LIGO ringdown) and a `-4.06%` / `-4.57%` QNM frequency shift.
- **Closure III (Regular Vacuum-Floor Black Hole, $\varepsilon_{\mathrm{vac}} \to 0^+$ at horizon + smooth saturation core $r_0$)** preserves a true horizon, resolves the central singularity ($K(0) = 24/r_0^4 < \infty$), satisfies EHT, LIGO ringdown, and NICER/GW170817 neutron stars seamlessly for $r_0 \sim 2\ell_P$, and yields crisp delayed echo targets (`108 ms` at $30\,M_\odot$, `225 ms` at $62\,M_\odot$).
- **Open Stage 2 Theoretical Target (`[OPEN]`):** Deriving the exact nonlinear vacuum-floor saturation scale $r_0$ directly from the microscopic 3D continuum equation of state $\varepsilon_{\mathrm{vac}}(\rho_E)$ rather than postulating Hayward's functional form.
