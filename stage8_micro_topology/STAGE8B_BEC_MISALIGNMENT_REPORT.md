# Stage 8B Report: Superfluid BEC Mode Mass ($m_{\mathrm{mode}} = 11.85\ \mathrm{eV}$) & Non-Thermal Coherent Misalignment Origin of $\Omega_{\mathrm{wave}}/\Omega_b = 5.364$

**Author:** H. Pavliuk (Independent Researcher, ORCID: `0009-0000-0899-3463`)  
**Verification Script:** `stage8_micro_topology/verify_stage8b_bec_misalignment.py` (`python -I`)  
**Deterministic JSON:** `stage8_micro_topology/results_stage8b_bec_misalignment.json` (`sha256[:16] = 7e4ebd3769431b86`)  
**Figure:** `stage8_micro_topology/fig_stage8b_bec_misalignment.png`

---

## 1. Executive Summary (Resolution of Open Question #2)

Stage 8B closes the physical micro-origin of the neutral 3D superfluid continuum wave-inertia component ($\Omega_{\mathrm{wave}} h^2 = 0.1200$, $\Omega_{\mathrm{wave}}/\Omega_b = 5.3643$, zero WIMP particles):

| Test / Audit | Quantitative Verification (`python -I`) | Verdict | Tag |
| :--- | :--- | :---: | :---: |
| **1. Exact 3D BEC Derivation of $m_{\mathrm{mode}}$** | Setting $T = T_c$ at $v_{\mathrm{crit}} = 500\ \mathrm{km/s}$ & $\rho_{\mathrm{gal}} = 0.01\,M_\odot/\mathrm{pc}^3$ uniquely fixes **$m_{\mathrm{mode}} = 11.848\ \mathrm{eV}$** | Reproduces exact $f_{\mathrm{sf}}$: Dwarf `0.999`, Spiral `0.915`, Group `0.407`, Bullet `0.000` ($T/T_c = 7.29$) | `[DERIVED]` |
| **2A. Heavy ADM Mode (`5.03 GeV`)** | $T/T_c(\mathrm{MW}) = 1.97\times 10^{22}$ ($\lambda_{\mathrm{dB}}/d = 1.42\times 10^{-11}$) | Cannot condense in galaxies | `[NO-GO]` |
| **2B. Thermal Relic at `11.85 eV`** | Free-streaming $\lambda_{\mathrm{FS}} = 40.7\ \mathrm{Mpc}$ (fails Lyman-$\alpha$ by `447×`); $\Omega_{\mathrm{th}} h^2 \le 0.085$ | Thermal WDM strictly excluded | `[NO-GO]` |
| **3. Exact Misalignment ODE vs Bessel** | `DOP853` vs $\Gamma(5/4)(2/x)^{1/4}J_{1/4}(x)$: err `9.38e-7`; $\kappa_{\mathrm{rad}}$: `0.4026` analytic vs `0.4031` num; $\langle w \rangle = -0.0014 \to 0$ | $T_{\mathrm{osc}} = 53.02\ \mathrm{TeV}$; $c_s^2(\mathrm{CMB}) = 8.67\times 10^{-58}$ (**100% COLD!**) | `[DERIVED]` |
| **4. Exact Scale $\phi_i$ for `5.364`** | $\Omega_{\mathrm{wave}}/\Omega_b = 5.364 \iff \phi_i = 3.274\times 10^{11}\ \mathrm{GeV}$ ($10^{11.52}\ \mathrm{GeV}$) | Sits directly at the canonical intermediate / PQ scale adjacent to Stage 3 Higgs $\mu_{\mathrm{inst}} \in [10^{9.6}, 10^{11.3}]\ \mathrm{GeV}$ | `[MODEL]` |
