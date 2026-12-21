# Unified Wave–Vortex Dynamics on Voronoi–Delaunay Complexes (UWVD v5.0.0)

**Author:** H. Pavliuk (Hryhorii Pavliuk, ORCID: [0009-0000-0899-3463](https://orcid.org/0009-0000-0899-3463))  
**Permanent Monograph Concept DOI:** [10.5281/zenodo.24966404](https://doi.org/10.5281/zenodo.24966404)  
**Active 5-Work Zenodo Portfolio (Concept DOIs):**
- Consolidated UPD Monograph v4.0.0: [10.5281/zenodo.24747001](https://doi.org/10.5281/zenodo.24747001)
- Unified Wave--Vortex Dynamics (UWVD) v5.0.0: [10.5281/zenodo.24966404](https://doi.org/10.5281/zenodo.24966404)
- Single-Action Emergent Gravity v4.0.0: [10.5281/zenodo.24799502](https://doi.org/10.5281/zenodo.24799502)
- Universal Emergent Gravitation v6.0.0: [10.5281/zenodo.24348874](https://doi.org/10.5281/zenodo.24348874)
- Experimentum Crucis 1 v7.0.0: [10.5281/zenodo.24339964](https://doi.org/10.5281/zenodo.24339964)  
**Repository:** [https://github.com/hrpavliuk-byte/Unified-3D-Vacuum-Capacity-Wave-Gravitation-VCWG](https://github.com/hrpavliuk-byte/Unified-3D-Vacuum-Capacity-Wave-Gravitation-VCWG)

## Release Summary (Version 5.0.0 — Synchronized with UPD v4.0.0 / AD-090)

This Zenodo deposit contains the **Version 5.0.0** standalone English wave--vortex monograph (*578 pages*) together with its clean LaTeX source (`latex/`), publication figures, universal UV/DEC Lean 4 algebraic proofs (`UWVD_Wave_Vortex_Formal_Proofs.lean`), and the verified Parts 15--18 numerical verification suite.

### Principal Architectural Updates in v5.0.0
1. **Exact Infrared General Relativity & 4D Cell-Saturation UV Core:** Synchronized with Author Decision AD-090 and consolidated action $S_{\mathrm{UPD}}^{\mathrm{v4}}$. Retires the historical `v2.x`/`v3.x` infrared khronon, tidal-screen, MOND-like, superfluid, and zero-DM capacity-wave branches. Retains the UV-finite 4D cell-occupancy/saturation filter $F_{\mathrm{LW}}^{(2)}(k^2) = (1 + s_{\min}^2 k^4)^{-2}$ (quantized via the symmetric Anselmi average-continuation contour without asymptotic particles, with Euclidean OS2 strictly assigned to the discrete Voronoi--Delaunay floor $r_0 = 2\ell_P$), 4D Poisson--Voronoi $SO(4)$ statistical isotropy ($T_{0000}/T_{0011} = 2.9827$, finite-volume $\delta c_{\mathrm{fluct}} = 1.23\times 10^{-40} \ll 10^{-29}$; Lorentzian sprinkling tagged `[CONDITIONAL]`), and Faddeev--Niemi Hopfion / $SU(3)_c$ vortex confinement.
2. **Regular Kerr Black Holes & Unitary Laboratory Quantum Gravity:** Preserves regular degenerate Kerr cores ($r_0 = 2\ell_P$, $\kappa_- = 0$), recovers exact one-loop Ashoke Sen logarithmic entropy ($+106/45$ mixed / $+77/90$ $J=0$, $A/4$ calibrated via $N_G = 48$), and establishes the strictly unitary *Experimentum Crucis 1* + QGEM baseline (zero spontaneous $10\,\mathrm{ms}$ Markovian collapse, reconciled with Donadi et al. 2021, XENONnT, and the unitary Page curve; non-Markovian Channel III separated as an optional `[POSTULATE]` fork).
3. **Hidden-Sector Topological Vortex Asymmetric SIDM & Live `CAMB 2.0.5` Planck 2018 + DESI DR2 Cosmology:** Presents the `[HYPOTHESIS]`/`[CALIBRATED]` perturbative Born Yukawa dark-vortex benchmark (`WP3_Born`: $m_V = 8.0\,\mathrm{GeV}$, $m_{\mathrm{med}} = 7.0\,\mathrm{MeV}$, $\alpha_d = 3.5\times 10^{-4}$, $\kappa = 0.40$, $\epsilon \equiv 0$, $\Delta N_{\mathrm{eff}} \le 0.056$, $\Omega_V h^2 = 0.1200$ at $\eta_V/\eta_B = 0.63$), live 149-galaxy SPARC isothermal (`0.1517 dex`) and gravothermal (`0.1537` vs NFW `0.1555 dex`) fits, SWELLS (`1.000`), KiDS-1000 ($\chi^2 = 5.04/5$, $p = 0.411$), Bullet Cluster ($\tau_{\mathrm{Bullet}} = 3.1\times 10^{-5}$), and live `CAMB 2.0.5` joint Planck 2018 + DESI DR2 refit ($H_0 = 68.66\,\mathrm{km\,s^{-1}\,Mpc^{-1}}$, KBC void `72.20`, $\Omega_m = 0.3000$, $\chi^2_{\mathrm{DESI}} = 11.87/13$, $S_8 = 0.8059$).
4. **Independent 28-Point Audit Status:** `20 PASS / 8 CONDITIONAL / 0 FAIL / 0 UNDEFINED`.

## Files Included

- `UWVD_Wave_Vortex_Treatise_v2_EN.pdf` — Compiled English UWVD v5.0.0 monograph (578 pages; filename retained for Zenodo default PDF preview compatibility on `10.5281/zenodo.24966404`)
- `UWVD_Wave_Vortex_Treatise_v5_0_0_Source_and_Verification.zip` — Complete English LaTeX source (`latex/`), figures, Parts 15--18 Python/JSON verification suite, and Lean 4.36.0 suites
- `UWVD_Wave_Vortex_Formal_Proofs.lean` — 18 universal ordered-field UV/DEC algebraic identities verified on Lean 4.36.0 (`0 sorry`, `0 custom axioms`)
- `UWVD_Ledger_Checks.lean` — 5 zero-axiom `UWVD v5.0.0` arithmetic ledger checks (`by decide`)
- `uwvd_v2_lean4_report.json` — Live Lean 4.36.0 kernel verification receipt for UWVD (`ALL_PASSED: true`)
- `UPD_v4_0_0_AD090_Formal_Proofs.lean` & `UPD_v4_0_0_AD090_Ledger.lean` & `lean4_v4_0_0_verification_report.json` — Companion `UPD v4.0.0 (AD-090)` Lean 4.36.0 suite (12 universal theorems + 8 zero-axiom ledgers / 88 exact checks)
- `CITATION.cff` — Machine-readable citation metadata (Permanent Concept DOI `10.5281/zenodo.24966404`)
- `LICENSE` — CC-BY-4.0 license text
- `MANIFEST_SHA256.txt` — LF-only SHA-256 checksums for all deposit files
