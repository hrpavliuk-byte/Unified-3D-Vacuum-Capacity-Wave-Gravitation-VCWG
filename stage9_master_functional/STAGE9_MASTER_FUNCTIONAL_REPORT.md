# Stage 9 Report: The Unified Master Functional of VCWG v1.0 ($\mathbf{\Psi}_{\mathrm{VCWG}}[\Sigma_{\mathrm{in}}, \Sigma_{\mathrm{out}}]$)

**Author:** H. Pavliuk (Independent Researcher, ORCID: `0009-0000-0899-3463`)  
**Verification Script:** `stage9_master_functional/verify_stage9_master_functional.py` (`python -I`)  
**Deterministic JSON:** `stage9_master_functional/results_stage9_master_functional.json` (`sha256[:16] = 94d9f1b039e78df7`)  
**Architecture Diagram:** `stage9_master_functional/fig_stage9_master_functional.png`

---

## 1. The Complete Unified Master Functional of VCWG v1.0 `[AXIOM / DERIVED]`

Every physical sector verified across Stages 1–8C (weak-field gravity, non-singular Closure III-SE black holes with $\kappa_- \equiv 0$, universal Standard Model coupling, 3D superfluid vortices/hopfions, BEC `11.85 eV` cold misalignment + galactic RAR, zero-$\Lambda$ Buchert void relaxation, and two-boundary timeless Bell correlations) is unified into a single **timeless, matrix-free, ghost-free, zero-$\Lambda$, zero-WIMP two-boundary 3D path functional** cut off at the physical Axiom A2 vacuum-depletion floor $a_{\min} = r_0 = 2\ell_P$:

$$\mathbf{\Psi}_{\mathrm{VCWG}}[\Sigma_{\mathrm{in}}, \Sigma_{\mathrm{out}}] = \int_{\substack{\mathcal{F}[\Sigma_{\mathrm{in}} \to \Sigma_{\mathrm{out}}] \\ a \ge r_0}} \mathcal{D}\gamma\,\mathcal{D}\mathbf{v}_d\,\mathcal{D}\Psi_{\mathrm{SM}}\,\mathcal{D}\Phi_w\; \exp\!\left(\frac{i}{\hbar}\,\mathcal{S}_{\mathrm{VCWG}}\big[\gamma, \mathbf{v}_d, \Psi_{\mathrm{SM}}, \Phi_w\big]\right),$$

where the **three fundamental continuum constants** $(\varepsilon_0, r_0, c_0)$ fix Newton's constant and Planck's constant directly from the Axiom A2 black-hole core boundary (Stage 7):

$$G = \frac{3 c_0^4}{8\pi \varepsilon_0 r_0^2} \quad (\text{err } 0.0), \qquad \hbar = \frac{2\pi}{3}\frac{\varepsilon_0 r_0^4}{c_0} \quad (\text{err } 2.0\times 10^{-16}), \qquad \frac{r_0}{\ell_P} \equiv 2, \qquad \Omega_\Lambda \equiv 0.$$

The **timeless Master Action** ($\delta_{\lambda \to \tilde{\lambda}(\lambda)} \mathcal{S}_{\mathrm{VCWG}} \equiv 0$ identically, Axiom A3) reads:

$$\mathcal{S}_{\mathrm{VCWG}} = \int_{\lambda_{\mathrm{in}}}^{\lambda_{\mathrm{out}}} d\lambda \int_{\mathbb{R}^3} d^3x\,\sqrt{\gamma}\;\Bigg[\;\underbrace{\frac{c_0^4}{8\pi G}\sqrt{\mathcal{R}_{\mathrm{eff}}\,\frac{\tilde{K}_{ij}\tilde{K}^{ij}-\tilde{K}^2}{c_0^2}}}_{\text{Timeless 3D BSW Gravity (A1, A3)}} \;+\; \underbrace{C\,\mathcal{L}_{\mathrm{floor}}(\varepsilon_0)}_{\text{Vacuum Floor } \rho\le\varepsilon_0\text{ (A2)}} \;+\; \underbrace{C\,\mathcal{L}_{\mathrm{SM}}(\Psi_{\mathrm{SM}})}_{\text{Universal SM + Knots (A6)}} \;+\; \underbrace{C\,\mathcal{L}_{\mathrm{sf}}(\Phi_w)}_{\text{Dual-Phase Superfluid (A1, A7)}}\;\Bigg] \;+\; \underbrace{\frac{c_0^3}{8\pi G}\int_{\partial\Sigma} d^3x\,\sqrt{\gamma}\, K}_{\text{Two-Boundary GHY (A3, A4)}}.$$

### Explicit Definition of Every Term
1. **Purely 3D Matrix-Free Geometric Variables:**
   - 3D conformal-shear metric: $\gamma_{ij}(\mathbf{x}, \lambda) = C^{-2}(\delta_{ij} + s_{ij})$, with transverse-traceless directional shear $s_{ij}$ ($\delta^{ij} s_{ij} = 0$) and divergence-free inviscid swirl $\mathbf{v}_d$ ($\nabla\cdot\mathbf{v}_d = 0$).
   - Relational 3D extrinsic velocity: $\tilde{K}_{ij} = \frac{1}{2}\big(\partial_\lambda\gamma_{ij} + D_i v_{d,j} + D_j v_{d,i}\big)$, physical extrinsic curvature $K_{ij} = \tilde{K}_{ij}/(c_0 C)$.
   - Effective gravitational potential density: $\mathcal{R}_{\mathrm{eff}} \equiv {}^{(3)}R - \frac{16\pi G}{c_0^4}\rho_{\mathrm{tot}}$, yielding the **emergent local capacity to permit change** (Axioms A2–A3):
     $$C(\mathbf{x}) \equiv \sqrt{\frac{\varepsilon_{\mathrm{vac}}(\mathbf{x})}{\varepsilon_0}} = \sqrt{\frac{\tilde{K}_{ij}\tilde{K}^{ij} - \tilde{K}^2}{c_0^2\,\mathcal{R}_{\mathrm{eff}}}}, \qquad d\tau(\mathbf{x}) = C(\mathbf{x})\,d\lambda.$$
2. **Vacuum-Depletion Floor Regulator $\mathcal{L}_{\mathrm{floor}}(\varepsilon_0)$ (Stages 2B–2C, 7):**
   Enforces $\varepsilon_{\mathrm{vac}} = \varepsilon_0 - \rho_{\mathrm{eff}} \ge 0$ ($\rho_{\mathrm{eff}} \le \varepsilon_0$, $s(R) \in [0, 4]$), selecting **Closure III-SE** inside black holes (WEC+NEC+DEC everywhere AND exact triple-root inner horizon $\kappa_- \equiv 0$) and a non-singular de Sitter bounce ($H_{\mathrm{dS}} = c_0 / r_0$) in the early universe.
3. **Universal Standard Model & Topological Defect Sector $\mathcal{L}_{\mathrm{SM}}(\Psi_{\mathrm{SM}})$ (Stages 3, 7, 8A, 8C):**
   Standard $SU(3)_c \times SU(2)_L \times U(1)_Y$ + Higgs + 3 generations coupled universally to the optical-acoustic line element $ds^2 = -C^2 c_0^2 d\lambda^2 + C^{-2}(\delta_{ij}+s_{ij})(dx^i - v_d^i d\lambda)(dx^j - v_d^j d\lambda)$, giving exact Plebanski–Dicke electrodynamics ($\epsilon_{\mathrm{EM}} = \mu_{\mathrm{EM}} = C^{-2}, Z \equiv 1$), 6/6 anomaly cancellation, heat-kernel OS2 positivity at $a_{\min} = r_0 = 2\ell_P$ with smooth 4D $SU(3)_c$ crossover ($C_V = 6.02$ at $\beta_c = 5.49$), and 3D superfluid vortex/hopfion flavor hierarchy ($\Delta r/\xi = 3.7332$).
4. **Dual-Phase Neutral Superfluid Continuum Sector $\mathcal{L}_{\mathrm{sf}}(\Phi_w)$ (Stages 4–5, 7, 8B):**
   $$\mathcal{L}_{\mathrm{sf}}(\Phi_w) = f_{\mathrm{sf}}(T/T_c)\left[\frac{2}{3} K_0 \big|\nabla\theta_w\big|^3 - g_c\,\theta_w\,\rho_b\right]_{\mathrm{screened}(R_{\mathrm{scr}})} + \big(1 - f_{\mathrm{sf}}\big)\left[\frac{1}{2C^2}(\partial_\lambda\phi_w)^2 - \frac{c_0^2}{2}|\nabla\phi_w|^2 - \frac{1}{2}\omega_0^2 \phi_w^2\right],$$
   with $m_{\mathrm{mode}} = \hbar\omega_0/c_0^2 = 11.848\ \mathrm{eV}$ uniquely fixed by 3D BEC at $v_{\mathrm{crit}} = 500\ \mathrm{km/s}$:
   - **Galaxies ($T < T_c$, $f_{\mathrm{sf}} \to 1$):** Euler–Lagrange on $|\nabla\theta_w|^3$ derives exact deep-MOND/SPARC RAR $g = \sqrt{g_N a_0}$ with $a_0 = c_0 H_0 / (2\pi)$ (tidal-screened inside $R_{\mathrm{scr}} = 26.4\ \mathrm{kAU}$ for Cassini).
   - **Clusters & Early Universe ($T > T_c$, $f_{\mathrm{sf}} = 0$):** Coherent misalignment of $\phi_w$ at $\phi_i = 3.274\times 10^{11}\ \mathrm{GeV}$ yields 100% cold dust ($c_s^2 = 8.7\times 10^{-58}$), exact 6-peak Planck CMB ($H_3/H_2 = 1.13$), Bullet Cluster lensing, and $\Omega_{\mathrm{wave}}/\Omega_b = 5.364$ — with **zero WIMP particles**.
5. **Zero-$\Lambda$ Inhomogeneous Averaging & Two-Boundary Bell Amplitude (Stages 4–5, 7, 8C):**
   - Spatial averaging of the inhomogeneous 3D continuum ($\Omega_\Lambda \equiv 0$) across the Buchert void–wall boundary produces $\Omega_{\mathrm{rel}} \propto f_v^2(1-f_v)$, beating flat $\Lambda$CDM on 13-bin DESI DR2 by $\Delta\chi^2 = -15.92$ with **zero free dark-energy parameters**.
   - Two-boundary path summation $\Sigma_{\mathrm{in}} \to \Sigma_{\mathrm{out}}$ (source + detector interaction, A3+A4) yields the optimal strictly local ($v \le c_0$) Bell measure ($S = 2.828427$, no-signaling $\le 2.2\times 10^{-16}$, Hall-optimal $0.0463\ \mathrm{bits}$, `0` quasar DPI loss).

---

## 2. Exact `SymPy` Verification Summary (`python -I`, `94d9f1b039e78df7`)

- **Proof 1 (SI Dimensional Closure):** All 6 sectors of $\mathcal{S}_{\mathrm{VCWG}}$ satisfy $[S_i]/[\hbar] \equiv 1$ identically (`M L^2 T^-1`).
- **Proof 2 (Timeless $\lambda$-Reparametrization Invariance):** $\delta_{\lambda \to \tilde{\lambda}}\mathcal{S}_{\mathrm{BSW}} \equiv 0$ and $\delta_{\lambda \to \tilde{\lambda}}\mathcal{S}_{\mathrm{SM+sf}} \equiv 0$ identically.
- **Proof 3 (BSW Capacity Elimination):** $\partial\mathcal{L}_{\mathrm{ADM}}/\partial C = 0$ recovers $C(\mathbf{x})$ and the exact BSW square-root Lagrangian with residual `0`.
- **Proof 4 (Plebanski–Dicke Electrodynamics):** $\epsilon_{\mathrm{EM}} = \mu_{\mathrm{EM}} = C^{-2}$, $Z \equiv 1$, $c_{\mathrm{light}} = c_0 C^2$ identically.
- **Proof 5 (Superfluid RAR Euler–Lagrange):** Radial variation of $\frac{2}{3} K_0 |\nabla\theta|^3 - g_c\theta\rho_b$ derives $g_{\mathrm{ph}} = \sqrt{(G M_b / r^2) a_0}$ with residual `0`.
