# Unified Wave–Vortex Dynamics on Voronoi–Delaunay Complexes (UWVD v2.1 / Release v4.0.0)

**Author:** H. Pavliuk (Hryhorii Pavliuk, Independent Researcher) · ORCID: [0009-0000-0899-3463](https://orcid.org/0009-0000-0899-3463)  
**Permanent Zenodo Concept DOI:** [10.5281/zenodo.24966404](https://doi.org/10.5281/zenodo.24966404) (CC-BY-4.0; Version 4.0.0, superseding earlier 3D VCWG v3.0 with the complete 550-page 3D/4D Voronoi–Delaunay monograph)  
**GitHub Repository:** [https://github.com/hrpavliuk-byte/Unified-3D-Vacuum-Capacity-Wave-Gravitation-VCWG](https://github.com/hrpavliuk-byte/Unified-3D-Vacuum-Capacity-Wave-Gravitation-VCWG)  
**Edition:** UWVD v2.1 — Comprehensive 550-Page Standalone Treatise  
**Related Permanent Concept DOIs:**
- Consolidated UPD Living Monograph: [10.5281/zenodo.24747001](https://doi.org/10.5281/zenodo.24747001)
- Single-Action Emergent Gravity: [10.5281/zenodo.24799502](https://doi.org/10.5281/zenodo.24799502)
- 4D $SU(3)$ Voronoi–Delaunay Dual-IV Bootstrap: [10.5281/zenodo.25141157](https://doi.org/10.5281/zenodo.25141157)
- 4D Foliated Voronoi–Delaunay Spectrum: [10.5281/zenodo.24500936](https://doi.org/10.5281/zenodo.24500936)
- Constructive 4D $SU(3)$ Loop-Space Mass Gap: [10.5281/zenodo.24315867](https://doi.org/10.5281/zenodo.24315867)

## Scope & Theoretical Foundations

This treatise provides a self-contained dual wave–vortex exposition of *Unified Phase Dynamics* (UPD) in 5 Parts, 12 Chapters, 4 Technical Appendices, 58 publication-grade figures (300 DPI), and 411 references:

- **Single Fundamental Scale:** One microscopic dimensional input $s_{\min} = \ell_P^2 / N_G$; the regular black-hole core parameter $r_0 = 2\ell_P = 2\sqrt{N_G s_{\min}}$ is treated explicitly as a derived/benchmark phenomenological ansatz ($\kappa_0 = 2$).
- **Canonical UV Filter:** Axiom 5 and Experiment 10 (Casimir UV saturation) use the covariant 4D double-quartic rational fakeon propagator $G_{\mathrm{LW}}^{(2)}(k) = k^{-2}(1 + s_{\min}^2 k^4)^{-2}$ — physically expressing the local superposition (sum) of all short-distance virtual vacuum waves meeting symmetrically at a point rather than an independent propagating particle (retiring the OS2-violating exponential filter $\exp(-s_{\min}^2\Box^2)$ to a historical counterexample in Chapter 2).
- **Field Content & $N_G$:** Official field content is $\mathrm{SM} + 3\nu_R$, retaining $N_G = 48$ ($A_1^{\mathrm{tot}} = +1$) via an explicit UV matching condition ($\xi_H(M_{\mathrm{UV}}) = 1/8$ in pure $\mathrm{SM} + 3\nu_R$, or $\xi_{\Phi_R} = 1/12$ in gauged $U(1)_{B-L}$); uncompensated $\xi = 0$ yields $A_1 = +4 \implies N_G = 12$.
- **Gauge-Invariant Soliton Stabilizer:** Chapter 3, Experiments 6B/8, and Lean 4 use the strictly gauge-invariant Faddeev–Niemi Skyrme–Faddeev functional $E_{\mathrm{FN}}[\mathbf{n}] = E_2 + E_4 = \alpha R + \beta_4 |Q_H|^{3/2}/R$ ($E_* \propto |Q_H|^{3/4}$, matching Vakulenko–Kapitansky).
- **Transparent Real-Data Audits:**
  - *Milky Way (Eilers et al. 2019, ApJ 871, 120 Table 1, 38 bins):* Exponential-tail response $\nu_D(y) = (1 - e^{-\sqrt{y}})^{-1}$ (distinct from the asymptotic quadrature envelope $\sqrt{Z^2+Z}$) with 0 dark-matter parameters and 1 fitted global baryonic mass normalization ($\times 1.41 \to M_b = 7.605 \times 10^{10}\,M_\odot$, max dev `0.93%` vs linear fit; nominal $M_b = 5.40 \times 10^{10}\,M_\odot$ gives `11.1%` max dev on $8\text{--}25\,\mathrm{kpc}$).
  - *Cosmology (Pantheon+1580, DES-Dovekie1820, DESI DR2, Planck 2018, ACT DR6/PR4):* NEC-obeying phase thawing ($k_{\mathrm{DE}}=1$) yields $\Delta\chi^2 = -2.79$ ($\Delta\mathrm{AIC} = -0.79$) on Pantheon+ and $\Delta\chi^2 = -4.02$ ($\Delta\mathrm{AIC} = -2.02$) on DES-Dovekie (explicitly noted as weak/marginal statistical preference, $|\Delta\mathrm{AIC}| \lesssim 2$; fixed $\lambda = 0.90$ gives $+0.13$ on Pantheon+).
  - *Flavor ($\delta_{\mathrm{CP}}$):* Single-modulus $\tau_q$ prediction $\delta_{\mathrm{CP}} = +14.2^\circ$ lies outside the $3\sigma$ range of NuFIT 6.0 with SK-atm ($124^\circ\text{--}364^\circ$), compatible only without SK-atm ($96^\circ\text{--}422^\circ$), directly testable by DUNE / Hyper-K ($SO(10)$ branch stays within $1\sigma$).
  - *4D $SU(3)_c$ Yang–Mills:* Strong-coupling Dual-IV gap ($\beta \le 0.5868$) and finite-cutoff ladder proved; uniform $a \to 0$ continuum crossover lemma $\mathcal{L}_{\mathrm{cross}}$ remains explicitly open.

## Standalone Reproduction

Dependencies: Python 3.10+, `numpy`, `scipy`, `matplotlib` (plus `pymupdf` for PDF audit and Lean 4.36.0 for formal checks). Zero external sibling-directory dependencies.

```bash
python -I -W error::RuntimeWarning verify_uwvd_v2_10exp_master.py
python formal_lean4/verify_uwvd_lean4.py
python audit_uwvd_v2_400p.py both
```

## Formal Verification Summary (Lean 4.36.0)

- `formal_lean4/UWVD_Wave_Vortex_Formal_Proofs.lean`: **18 universal ordered-field algebraic identities** (0 `sorry`, 0 warnings, 0 custom axioms).
- `formal_lean4/UWVD_Ledger_Checks.lean`: **4 zero-axiom arithmetic ledger consistency checks** of reported Python outputs (explicitly separated from theorems).
- `Formal_Lean4_Verification/`: **112 inherited companion UPD theorems** (bundled for cross-reference; independent external audit status: open).

## License

Creative Commons Attribution 4.0 International (CC-BY-4.0). International deliverables (`UWVD_Wave_Vortex_Treatise_v2_EN.pdf`, `MANIFEST_SHA256.txt` with LF newlines) are strictly in English; `*_LOCAL_RU.*` files are for local researcher use only and excluded from `MANIFEST_SHA256.txt`.
