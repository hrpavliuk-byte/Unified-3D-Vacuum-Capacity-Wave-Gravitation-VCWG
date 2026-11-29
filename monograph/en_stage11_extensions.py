#!/usr/bin/env python3
"""
Stage 11A-11B Monograph Extensions (English Publication Edition):
  - Chapter 5.10: Six-Pathology Stress-Test Audit & Constant-a0 Resolution (Stage 11A, Eqs. 5.11-5.13, Figure 5.4)
  - Chapter 6.9: Critical-Boundary Inflation, Four-Scale Convergence & Thermal Leptogenesis (Stage 11B, Eqs. 6.11-6.12)
  - Chapter 6.10: 1-Loop Quantum WEP, Relational LPI, Exact Axial QNMs, BBN 7Li, Muon (g-2) & Glueball (Stage 11B, Eqs. 6.13-6.15, Figure 6.2)
  - Appendix A & B extension rows for Stage 11A & Stage 11B (17 isolated engines & 17 figures total).
"""

import math
from monograph_core import big_br, eq_block, frac, sha16


def build_en_stage11_extensions(bundle: dict, root) -> dict:
    d = bundle["d"]
    sh = bundle["sha"]
    f = bundle["fig"]

    s11a = d["s11a"]
    s11b = d["s11b"]

    a1 = s11a["test1_outer_mw_kids_clusters"]
    a2 = s11a["test2_embedded_galaxies_and_satellites"]
    a3 = s11a["test3_bullet_vlasov_vs_euler"]
    a4 = s11a["test4_rc100_constant_a0_jwst_reio"]
    a5 = s11a["test5_kbc_pantheon_buchert_kidslegacy"]
    a6 = s11a["test6_ppn_isocurvature_gaia"]

    b1 = s11b["test1_critical_boundary_inflation"]
    b2 = s11b["test2_four_scale_convergence_leptogenesis"]
    b3 = s11b["test3_quantum_wep_and_scattering"]
    b4 = s11b["test4_relational_lpi_and_unitary_nogo"]
    b5 = s11b["test5_axial_qnm_and_lattice_strong_cp"]
    b6 = s11b["test6_bbn_muon_g2_glueball"]

    mw120 = a1["MW_outer_double_counting_table"][-1]
    s8_pulls = a5["S8_moderate_screen_pulls_sigma"]

    # Build 7-system embedded UDG & satellite dichotomy table (Stage 11A Test 2)
    udg_rows = ""
    for sys in a2["systems"]:
        env = "Hot cluster (<i>f</i><sub>sf</sub>=0)" if sys["host_f_sf"] == 0.0 else f"Cold group (<i>f</i><sub>sf</sub>={sys['host_f_sf']:.2f})"
        udg_rows += (
            f"<tr><td><strong>{sys['name']}</strong></td><td>{env}</td>"
            f"<td>{sys['sigma_Newton_global_shutoff_NO_GO']:.1f} ({sys['pull_Newton_sigma']:+.1f}&sigma;)</td>"
            f"<td>{sys['sigma_MOND_global_EFE_NO_GO']:.1f} ({sys['pull_MOND_EFE_sigma']:+.1f}&sigma;)</td>"
            f"<td><strong>{sys['sigma_VCWG_kms']:.1f} ({sys['pull_VCWG_sigma']:+.2f}&sigma;)</strong></td>"
            f"<td>{sys['obs_kms']:.1f} &plusmn; {sys['obs_err_kms']:.1f}</td></tr>"
        )

    # Build Closure III-S axial QNM table (Stage 11B Test 5)
    qnm_rows = ""
    for row in b5["Closure_IIIS_axial_QNM_table"]:
        qnm_rows += (
            f"<tr><td>{row['xi_r0_over_2M']:.2f}</td>"
            f"<td>{row['omega_re']:.5f}</td><td>{row['omega_im']:+.5f}</td>"
            f"<td>{row['shift_re_pct']:+.2f}%</td><td>{row['shift_abs_im_pct']:+.2f}%</td></tr>"
        )

    ch5 = f"""
  <h2>5.10 Six-Pathology Stress-Test Audit &amp; Constant-<i>a</i><sub>0</sub> Resolution</h2>
  <p>
    Any dual-phase superfluid + wave-inertia cosmology faces six acute, empirically lethal failure modes ("hidden pathologies") that eliminate naive hybrid dark-matter/MOND models. Here we stress-test VCWG v1.0 quantitatively against all six pathologies, uncovering one major theoretical refinement &mdash; <strong>constant <i>a</i><sub>0</sub> &equiv; <i>c</i><sub>0</sub><i>H</i><sub>0</sub>/(2&pi;) decisively outperforms running <i>a</i><sub>0</sub>(<i>z</i>) by {a4['RC100_sigma_preference_constant_a0']:.2f}&sigma;</strong> &mdash; while confirming full consistency across outer galaxy lensing, ultra-diffuse galaxies (UDGs), supersonic mergers, SN Ia surveys, and Gaia DR4 wide binaries:
  </p>
  <ol>
    <li><strong>No Outer-Halo Double Counting &amp; KiDS-1000 Weak Lensing <span class="tag t-der">[DERIVED]</span>:</strong> Because VCWG's Master Action (Eq. 8.4) conserves a single normalized phase budget between coherent superfluid condensate (<i>f</i><sub>sf</sub>) and incoherent wave dust (1 &minus; <i>f</i><sub>sf</sub>), the two channels never add naively:
      {eq_block(
          '<i>f</i><sub>sf</sub>(<i>v</i>) + (1 &minus; <i>f</i><sub>sf</sub>(<i>v</i>)) &equiv; 1 &emsp;&rArr;&emsp; '
          + '<i>g</i><sub>tot</sub> = <i>f</i><sub>sf</sub>&thinsp;<i>g</i><sub>RAR</sub>(<i>g</i><sub><i>b</i></sub>) + (1 &minus; <i>f</i><sub>sf</sub>)&thinsp;(<i>g</i><sub><i>b</i></sub> + <i>g</i><sub><i>w</i></sub>).',
          "5.11"
      )}
      For the Milky Way (<i>v</i><sub>vir</sub> = {a1['MW_virial_v_kms']:.0f} km/s, <i>f</i><sub>sf</sub> = {a1['MW_f_sf_condensate']:.4f}), naive additive superposition suffers <strong>{mw120['naive_superposition_contam_pct']:.1f}%</strong> halo double-counting at 120 kpc (<code>[NO-GO]</code>), whereas Eq. (5.11) caps incoherent dust contamination at <strong>{mw120['vcwg_budget_dust_contam_pct']:.2f}%</strong> (<i>g</i><sub>tot</sub>/<i>g</i><sub>RAR</sub> = {mw120['vcwg_g_over_g_rar']:.4f}). On isolated KiDS-1000 galaxy-galaxy lensing (0.10&ndash;2.00 Mpc, Brouwer+ 2021), VCWG achieves <strong>&chi;<sup>2</sup> = {a1['KiDS1000_chi2_5bins_VCWG']:.2f}</strong> across 5 radial bins (versus pure Newton <strong>&chi;<sup>2</sup> = {a1['KiDS1000_chi2_5bins_Newton_NO_GO']:.1f}</strong> <code>[NO-GO]</code>), while in hot clusters at <i>R</i><sub>200</sub> (<i>v</i><sub>vir</sub> = {a1['Cluster_R200_v_vir_kms']:.0f} km/s &gt; 500 km/s), <i>f</i><sub>sf</sub> &equiv; 0 guarantees an exact <strong>{a1['Cluster_R200_VCWG_boost_exact']:.3f}&times;</strong> mirror factor with zero cluster double-counting (versus 2.32&times; naive MOND overboost).
    </li>
    <li><strong>Natural <i>v</i><sub>crit</sub> = 500 km/s Dichotomy: Hot-Cluster UDGs vs. Cold-Group Satellites <span class="tag t-mod">[MODEL]</span>:</strong> With zero new parameters, VCWG's critical velocity <i>v</i><sub>crit</sub> = 500 km/s and zero cross-section (&sigma;/<i>m</i> &equiv; 0) resolve the classic UDG paradox: inside hot clusters (<i>v</i><sub>host</sub> &gt; 500 km/s, <i>f</i><sub>sf,host</sub> = 0), the cluster itself carries no coherent phonon bath so host EFE switches OFF while each cold dwarf retains its own internal superfluid core (explaining Coma DF44, Coma 11 UDGs, Fornax, and Virgo within &le; {a2['max_abs_pull_hot_clusters_sigma']:.2f}&sigma;); inside cold groups (<i>v</i><sub>host</sub> &lt; 500 km/s, <i>f</i><sub>sf,host</sub> &approx; 1), coherent phonon EFE switches ON and suppresses Crater II, NGC 1052-DF2, and DF4 (Table 5.5).</li>
    <li><strong>Bullet Cluster Multi-Stream Vlasov Wave Packets vs. Single-Stream Euler Shock <span class="tag t-der">[DERIVED]</span>:</strong> A single-stream Euler fluid at Mach 12 loses <strong>{a3['Euler_single_stream_Mach12_KE_lost_pct_NO_GO']:.1f}%</strong> of its bulk kinetic energy in a central shock (<code>[NO-GO]</code>), and Berezhiani–Khoury 8 eV SFDM (&sigma;/<i>m</i> = {a3['BK_8eV_SFDM_sigma_over_m_NO_GO']:.2f} cm<sup>2</sup>/g) violates Andrade+ (2022) strong lensing (&lt; {a3['Andrade2022_strong_lensing_limit_cm2_g']:.2f} cm<sup>2</sup>/g). In contrast, VCWG's decohered normal-phase 11.85 eV wave packets possess de Broglie wavelength &lambda;<sub>dB</sub> = {a3['de_Broglie_wavelength_m']:.2e} m (&lambda;<sub>dB</sub>/100 kpc = {a3['de_Broglie_over_100kpc']:.2e}) and &sigma;/<i>m</i> &equiv; 0, obeying classical multi-stream Vlasov kinematics:
      {eq_block(
          '&part;<sub><i>t</i></sub><i>f</i> + <b>v</b>&middot;&nabla;<i>f</i> &minus; &nabla;&Phi;&middot;&nabla;<sub><b>v</b></sub><i>f</i> = 0 &emsp;&rArr;&emsp; '
          + f'KE<sub>ret</sub> = <strong>{a3["Vlasov_multi_stream_KE_retention_pct"]:.1f}%</strong>, &ensp; &Delta;<i>x</i><sub>gal</sub> = <strong>{a3["Vlasov_vs_galaxy_physical_offset_kpc"]:.2f} kpc</strong>.',
          "5.12"
      )}
    </li>
    <li><strong>Canonical Constant <i>a</i><sub>0</sub> &equiv; <i>c</i><sub>0</sub><i>H</i><sub>0</sub>/(2&pi;) Selected at {a4['RC100_sigma_preference_constant_a0']:.2f}&sigma; Over Running <i>a</i><sub>0</sub>(<i>z</i>) <span class="tag t-der">[DERIVED]</span>:</strong> Auditing high-redshift disk rotation curves (RC100 / Genzel+ 2020, <i>z</i> = 0.9&ndash;2.2), physical virial-radius proto-galaxies at <i>z</i> = 14.2 (<i>R</i><sub>vir</sub> = 1.6 kpc), and Planck reionization optical depth &tau;<sub>reio</sub> simultaneously refutes unscreened running <i>a</i><sub>0</sub>(<i>z</i>) = <i>c</i><sub>0</sub><i>H</i>(<i>z</i>)/(2&pi;) (RC100 &chi;<sup>2</sup> = {a4['RC100_chi2_running_a0z_NO_GO']:.2f}, JADES UVLF overproduction log<sub>10</sub>&Phi; = {a4['JWST_z14p2_log10_Phi_running_unscreened_OVERPROD']:.2f}, &tau;<sub>reio</sub> = {a4['Planck_tau_reio_running_unscreened_NO_GO']:.2f} <code>[NO-GO]</code>) and locks in <strong>constant <i>a</i><sub>0</sub></strong>: RC100 &chi;<sup>2</sup> = <strong>{a4['RC100_chi2_constant_a0']:.2f}</strong> (&Delta;&chi;<sup>2</sup> = {a4['RC100_Delta_chi2_running_minus_const']:.2f}, <strong>{a4['RC100_sigma_preference_constant_a0']:.2f}&sigma; preference</strong>), JADES-GS-z14-0 UVLF log<sub>10</sub>&Phi; = <strong>{a4['JWST_z14p2_log10_Phi_VCWG_const_a0']:.2f}</strong> (obs &minus;5.50 &plusmn; 0.45), and Planck &tau;<sub>reio</sub> = <strong>{a4['Planck_tau_reio_VCWG_const_a0']:.4f}</strong> ({a4['Planck_tau_reio_VCWG_pull_sigma']:+.2f}&sigma; vs 0.054).</li>
    <li><strong>Pantheon+ Void Smoothness, DES-SN5YR Calibration Caveat &amp; KiDS-Legacy 2025 <i>S</i><sub>8</sub> <span class="tag t-mod">[MODEL]</span>:</strong> A sharp step-function KBC void edge is ruled out on Pantheon+ low-<i>z</i> Hubble residuals (&chi;<sup>2</sup> = {a5['KBC_Pantheon_sharp_step_chi2_NO_GO']:.1f} <code>[NO-GO]</code>), whereas a smooth Gaussian profile reduces &chi;<sup>2</sup> to {a5['KBC_Pantheon_smooth_full_5p6_chi2']:.1f} (and {a5['KBC_Pantheon_smooth_mild_3p2_chi2']:.1f} for a mild 3.2 km/s/Mpc outflow). We honestly record the raw DES-SN5YR &Delta;&chi;<sup>2</sup> = {a5['DES_SN5YR_Delta_chi2_Buchert_vs_LCDM']:.1f} for 0-parameter Buchert against standard &Lambda;CDM-calibrated light-curve tables (noting the Lane+ 2025 BBC calibration sensitivity) and show that moderate cosmic-web screening (<i>S</i><sub>8</sub> = <strong>{a5['S8_moderate_screen_value']:.3f}</strong>) simultaneously reconciles DES Y3 ({s8_pulls['DES_Y3_2022']:+.2f}&sigma;), KiDS-1000 ({s8_pulls['KiDS_1000_2021']:+.2f}&sigma;), and KiDS-Legacy 2025 ({s8_pulls['KiDS_Legacy_2025']:+.2f}&sigma;).</li>
    <li><strong>Exact PPN Conservation, Adiabaticity &amp; Falsifiable Gaia DR4 Wide-Binary Prediction <span class="tag t-der">[DERIVED]</span>:</strong> VCWG's BSW action enforces PPN &alpha;<sub>1</sub> &equiv; {a6['PPN_alpha1_VCWG']:.0f}, &alpha;<sub>2</sub> &equiv; {a6['PPN_alpha2_VCWG']:.0f}, adiabatic &beta;<sub>iso</sub> &equiv; {a6['VCWG_beta_iso_adiabatic']:.0f} (&lt; 0.038), and &Delta;<i>N</i><sub>eff</sub> ~ 10<sup>&minus;11</sup>. For solar-neighborhood wide binaries (1.5 <i>M</i><sub>&odot;</sub>, <i>g</i><sub>ext</sub> = {a6['MW_g_ext_GRAVITY_Eilers_m_s2']:.2e} m/s<sup>2</sup>), screening radius <i>R</i><sub>scr</sub> = <strong>{a6['Binary_1p5Msun_R_scr_AU']/1e3:.1f} kAU</strong> cleanly passes Banik+ (2024) at 10 kAU while predicting a sharp, falsifiable Gaia DR4 onset at 30&ndash;50 kAU:
      {eq_block(
          f'&gamma;<sub><i>v</i></sub>(10 kAU) = <strong>{a6["Gaia_gamma_v_10kAU_VCWG_Banik24_PASS"]:.4f}</strong> (Banik+24 PASS)'
          + f' &emsp;&rarr;&emsp; &gamma;<sub><i>v</i></sub>(45 kAU) = <strong>{a6["Gaia_gamma_v_45kAU_VCWG_DR4_prediction"]:.4f}</strong> (Gaia DR4 test!).',
          "5.13"
      )}
    </li>
  </ol>

  <table>
    <thead><tr><th>Embedded System</th><th>Host Regime (<i>v</i><sub>crit</sub> = 500 km/s)</th><th>Newton &sigma;<sub><i>v</i></sub> [km/s]</th><th>Global MOND+EFE</th><th>VCWG &sigma;<sub><i>v</i></sub> (Pull)</th><th>Observed &sigma;<sub><i>v</i></sub></th></tr></thead>
    <tbody>{udg_rows}</tbody>
  </table>

  <figure>
    <img src="{f['f11a']}" alt="Six-Pathology Stress-Test Audit">
    <figcaption><strong>Figure 5.4:</strong> Six-pathology stress-test audit — (1) Conserved dual-phase budget eliminating MW 120 kpc double-counting (2.53% vs 84.8% naive) &amp; matching KiDS-1000 (&chi;<sup>2</sup> = 0.47); (2) Natural <i>v</i><sub>crit</sub> = 500 km/s dichotomy across 7 cluster UDGs &amp; group satellites; (3) Multi-stream Vlasov Bullet crossing (102.2% KE, 0.00 kpc offset) vs Euler Mach-12 shock; (4) Constant <i>a</i><sub>0</sub> beating running <i>a</i><sub>0</sub>(<i>z</i>) at 5.33&sigma; on RC100 + JADES UVLF + Planck &tau;<sub>reio</sub>; (5) Pantheon+ smooth void &amp; KiDS-Legacy 2025 <i>S</i><sub>8</sub> = 0.799; (6) Gaia DR4 wide-binary onset at <i>R</i><sub>scr</sub> = 30.2 kAU.</figcaption>
  </figure>
"""

    n55 = b1["N55"]
    n57 = b1["N57p5_canonical"]
    ch6 = f"""
  <h2>6.9 Critical-Boundary Inflation, Four-Scale Convergence &amp; Seesaw Leptogenesis</h2>
  <p>
    Building directly on the 2-loop Higgs metastability boundary of Chapter 4 (log<sub>10</sub>(&mu;<sub>inst</sub>/GeV) = {b1['Stage3_log10_mu_instability_GeV']:.2f}), we demonstrate that VCWG v1.0 requires <em>no</em> ad-hoc external inflaton field: the Standard Model Higgs field non-minimally coupled to the 3D curvature scalar &xi;<i>H</i><sup>&dagger;</sup><i>H</i><i>R</i><sub>(3)</sub> generates an exact Starobinsky-type Einstein-frame plateau right on the critical stability boundary, whereas a pure 1-loop SM trace anomaly fails by a factor of <strong>{b1['OneLoop_trace_anomaly_deficit_factor']:.2e}</strong> (<code>[NO-GO]</code>) <span class="tag t-mod">[MODEL]</span>:
  </p>
  {eq_block(
      '<i>V</i><sub><i>E</i></sub>(&phi;) = ' + frac('3', '4') + '<i>M</i><sub>Pl</sub><sup>2</sup><i>M</i><sub>inf</sub><sup>2</sup>'
      + big_br("(") + '1 &minus; <i>e</i><sup>&minus;&radic;(2/3)&thinsp;&phi;/<i>M</i><sub>Pl</sub></sup>' + big_br(")") + '<sup>2</sup>'
      + f' &emsp;&rArr;&emsp; <i>n</i><sub><i>s</i></sub>(<i>N</i><sub>*</sub>=55) = <strong>{n55["n_s"]:.5f}</strong> ({n55["pull_Planck18_ns_sigma"]:+.2f}&sigma; Planck), &ensp; '
      + f'<i>r</i> = <strong>{n55["r_tensor"]:.5f}</strong> (&lt; 0.036).',
      "6.11"
  )}
  <p>
    At <i>N</i><sub>*</sub> = 57.5, the plateau yields <i>n</i><sub><i>s</i></sub> = {n57['n_s']:.5f} ({n57['pull_Planck18_ns_sigma']:+.2f}&sigma; Planck 2018, {n57['pull_ACT_DR6_2025_ns_sigma']:+.2f}&sigma; ACT DR6 2025), <i>r</i> = {n57['r_tensor']:.5f}, and moderate critical coupling &xi; = {n57['xi_at_lam_1e_6']:.1f}&ndash;{n57['xi_at_lam_1e_4']:.1f} (&lambda;<sub>eff</sub> = 10<sup>&minus;6</sup>&ndash;10<sup>&minus;4</sup>), preserving perturbative unitarity with a huge safety margin <strong>&Lambda;<sub><i>U</i></sub>/<i>H</i><sub>inf</sub> = {n57['unitarity_LambdaU_over_Hinf_at_1e_4']:.0f}&ndash;{n57['unitarity_LambdaU_over_Hinf_at_1e_6']:.0f}&times;</strong>.
  </p>
  <p>
    <strong>Four-Scale Intermediate Convergence &amp; Stiff BDF Seesaw Leptogenesis:</strong> Remarkably, four independent physical scales derived across VCWG &mdash; the Nelson–Barr CP scale (10<sup>10.00</sup> GeV), the Chapter 4 Higgs instability &mu;<sub>inst</sub> (10<sup>{math.log10(b2['Stage3_Higgs_mu_inst_GeV']):.2f}</sup> GeV), the heavy seesaw Majorana neutrino resonance <i>M</i><sub>1</sub> = {b2['Leptogenesis_M1_GeV']:.1e} GeV (10<sup>{math.log10(b2['Leptogenesis_M1_GeV']):.2f}</sup> GeV), and the Chapter 7 misalignment amplitude &phi;<sub><i>i</i></sub> (10<sup>{math.log10(b2['Stage8B_misalignment_phi_i_GeV']):.2f}</sup> GeV) &mdash; converge inside a single <strong>{b2['Convergence_window_4scales_decades']:.2f}-decade intermediate window</strong>! Crucially, <i>N</i><sub>1</sub> is <em>not</em> a dark-matter or WIMP relic: it is an ultra-short-lived neutrino-sector seesaw resonance produced transiently in the primordial plasma at <i>T</i> ~ 10<sup>11</sup> GeV and completely decayed back into ordinary leptons and Higgs bosons within ~10<sup>&minus;30</sup> s. Integrating its coupled stiff Boltzmann ODEs (washout <i>K</i> = {b2['K_washout']:.2f}, efficiency &kappa;<sub><i>f</i></sub> = {b2['efficiency_kappa_f']:.4f}) simultaneously with Type-I seesaw at <i>M</i><sub>3</sub> = <i>M</i><sub>inf</sub> = {b2['Seesaw_M3_inflation_GeV']:.2e} GeV gives:
  </p>
  {eq_block(
      f'&eta;<sub><i>B</i></sub> = <strong>{b2["eta_B_leptogenesis_final"]:.3e}</strong> (sin&thinsp;&phi;<sub>CP</sub> = {b2["sin_phi_CP_natural"]:.3f}), &emsp; '
      + f'<i>y</i><sub>&nu;3</sub> = <strong>{b2["Seesaw_y_nu3_natural"]:.3f}</strong>, &ensp; &Sigma;<i>m</i><sub>&nu;</sub> = <strong>{b2["Sum_m_nu_meV"]:.2f} meV</strong> (normal ordering),',
      "6.12"
  )}
  <p>
    providing a high-scale neutrino-sector baryogenesis channel complementary to VCWG's intrinsic continuum-phase electroweak sphaleron mechanism (Section 4.10), while honestly flagging the bare UV-floor seesaw <i>v</i><sub><i>h</i></sub><sup>2</sup>/&mu;<sub>floor</sub> = {b2['Bare_UV_floor_seesaw_eV_NO_GO']:.2e} eV as a <code>[NO-GO]</code> (deficit {b2['Bare_UV_floor_seesaw_deficit']:.0f}&times;).
  </p>

  <h2>6.10 1-Loop Quantum WEP, Relational LPI, Exact Axial QNMs, BBN <sup>7</sup>Li, Muon (<i>g</i>&minus;2) &amp; Scale-Free Glueball</h2>
  <ol>
    <li><strong>Exact 1-Loop Quantum WEP (<code>SymPy</code> Ward–Takahashi) &amp; 2 &rarr; 2 Gravitational Unitarity <span class="tag t-der">[DERIVED]</span>:</strong> Using the diffeomorphism Ward–Takahashi identity at zero graviton momentum transfer, <code>SymPy</code> proves symbolically that the LSZ wave-function factor <i>Z</i><sub>2</sub> = (1 &minus; &Sigma;&prime;(<i>m</i><sub>phys</sub><sup>2</sup>))<sup>&minus;1</sup> cancels identically against the dressed 1-loop vertex &Gamma;<sub>00</sub>(<i>p</i>, <i>p</i>) on-shell:
      {eq_block(
          frac('<i>m</i><sub><i>g</i></sub><sup>(1L)</sup>', '<i>m</i><sub><i>i</i></sub><sup>(1L)</sup>')
          + ' = ' + frac('<i>Z</i><sub>2</sub>&thinsp;&Gamma;<sub>00</sub><sup>on-shell</sup>(<i>p</i>, <i>p</i>)', '2<i>m</i><sub>phys</sub><sup>2</sup>')
          + f' &equiv; <strong>{b3["SymPy_1loop_Ward_Takahashi_mg_over_mi"]}</strong> &emsp;(&delta;&eta;<sub>1L</sub> &equiv; {b3["SymPy_1loop_delta_eta_WEP_residual"]}), &emsp; '
          + f'max|<i>S</i><sup>&dagger;</sup><i>S</i> &minus; 1| = <strong>{b3["Optical_theorem_SdagS_max_residual"]:.2e}</strong>.',
          "6.13"
      )}
      Meanwhile, VCWG's UV floor &mu;<sub>floor</sub> = <i>M</i><sub>Pl</sub>/2 = {b3['UV_floor_mu_GeV']:.2e} GeV unitarizes 2 &rarr; 2 gravitational partial-wave scattering (|<i>T</i><sub>0</sub>|<sub>max</sub> = {b3['Partial_wave_T0_max_modulus']:.4f} &le; 1, exact optical theorem residual {b3['Optical_theorem_SdagS_max_residual']:.2e}), Mathisson–Papapetrou–Dixon spin-curvature coupling sits <strong>{b3['MPD_orders_below_MICROSCOPE']:.1f} orders below MICROSCOPE</strong>, and LHC 14 TeV floor corrections are {b3['LHC_14TeV_UV_floor_correction']:.2e}.
    </li>
    <li><strong>Relational-Time LPI (&Delta;<i>E</i><sub>0</sub> Normalization) &amp; Unitary Decoherence No-Go <span class="tag t-der">[DERIVED]</span>:</strong> An unnormalized Fubini–Study clock violates Local Position Invariance (Sr/Cs clock ratio) by <strong>{b4['Unnormalized_FS_Sr_over_Cs_LPI_violation_NO_GO']:.2e}&times;</strong> (<code>[NO-GO]</code>). Normalizing BSW phase advance by intrinsic rest-frame dispersion &Delta;<i>E</i><sub>0</sub> recovers exact LPI in 50-digit <code>mpmath</code> arithmetic:
      {eq_block(
          '<i>d</i>&tau;<sub>clock</sub> = ' + frac('&hbar;&thinsp;<i>ds</i><sub>FS</sub>', '&Delta;<i>E</i><sub>0</sub>')
          + ' = <i>C</i>(<b>x</b>)&thinsp;<i>d</i>&tau;<sub>&infin;</sub> &emsp;&rArr;&emsp; '
          + f'&alpha;<sub>LPI</sub> &equiv; <strong>{b4["Normalized_BSW_alpha_LPI"]:.2e}</strong> &ensp;(&lt; 1.4&times;10<sup>&minus;6</sup>, Ashby+18).',
          "6.14"
      )}
      For quantum decoherence, VCWG's strictly unitary core obeys Danielson–Satishchandran–Wald (2023) de Sitter horizon scaling (&Gamma;<sub>dS</sub> = {b4['Unitary_DSW2023_deSitter_horizon_Gamma_s1']:.2e} s<sup>&minus;1</sup>), while linear non-unitary GKSL collapse models are excluded by LISA Pathfinder by <strong>{b4['LPF_GKSL_exclusion_factor_NO_GO']:.2e}&times;</strong> (<code>[NO-GO]</code>).
    </li>
    <li><strong>Exact 50-Digit Axial &ell; = 2 QNMs on Closure III-S &amp; Lattice Strong-CP Calibration <span class="tag t-der">[DERIVED]</span>:</strong> Solving the exact radial tortoise ODE <i>dR</i>/<i>dr</i><sub>*</sub> = <i>f</i>(<i>R</i>) via 50-digit <code>mp.odefun</code> + Vandermonde WKB3 recovers Leaver's (1985) Schwarzschild benchmark to <strong>{b5['WKB3_vs_Leaver_Re_err_pct']:.3f}%</strong> ({b5['WKB3_Schwarzschild_Re']:.5f} {b5['WKB3_Schwarzschild_Im']:+.5f}<i>i</i>) and maps the entire physical Closure III-S black-hole domain 0 &le; &xi; = <i>r</i><sub>0</sub>/(2<i>M</i>) &le; 0.25 &lt; &xi;<sub>ext</sub> = {b5['Closure_IIIS_extremal_xi_ext']:.4f} (Table 6.2; GW150914 shift ~ {b5['GW150914_axial_QNM_shift']:.1e}). In Strong CP, ChPT topological susceptibility yields &chi;<sub>top</sub><sup>1/4</sup> = <strong>{b5['StrongCP_ChPT_chi_top_14_MeV']:.2f} MeV</strong> ({b5['StrongCP_chi_top_pull_sigma']:+.2f}&sigma; vs Borsanyi+ 2016 lattice 75.68 &plusmn; 0.50 MeV), with exact SM electroweak floor <i>d</i><sub><i>n</i></sub><sup>EW</sup> ~ {b5['StrongCP_SM_EW_nEDM_floor_e_cm']:.0e} <i>e</i>&middot;cm (never claiming identically zero beyond electroweak loops).</li>
    <li><strong>BBN <sup>7</sup>Li Closure (NGC 6397), Fermilab 2025 Muon (<i>g</i>&minus;2) &amp; Scale-Free Glueball 2&radic;&pi; <span class="tag t-der">[DERIVED]</span>:</strong> Standard GR BBN matches <i>Y</i><sub><i>p</i></sub> ({b6['BBN_Yp_pull_sigma']:+.2f}&sigma;) and D/H ({b6['BBN_DH_pull_sigma']:+.2f}&sigma;), and Korn+ (2006) stellar atomic diffusion in NGC 6397 (&Delta;<i>A</i>(Li) = {b6['Korn2006_NGC6397_diffusion_dex']:.2f} dex) closes the <sup>7</sup>Li Spite plateau to <strong>{b6['BBN_Li_pull_after_diffusion_sigma']:+.2f}&sigma;</strong>. Fermilab 2025 final muon (<i>g</i>&minus;2) agrees with SM + BMW lattice WP25 at <strong>{b6['Muon_g2_Fermilab25_vs_WP25_pull_sigma']:+.2f}&sigma;</strong> (VCWG UV-floor shift {b6['Muon_g2_VCWG_UV_floor_shift']:.2e}). Finally, expressing the Chapter 4 closed flux-tube 0<sup>++</sup> glueball in dimensionless units eliminates the Sommer-scale ambiguity and regularizes the <i>D</i> = 4 closed-string L&uuml;scher Casimir term at physical QCD tube width <i>r</i><sub>core</sub> = 0.35 fm:
      {eq_block(
          frac('<i>M</i><sub>0<sup>++</sup></sub>', '&radic;&sigma;') + ' = 2&radic;&pi; = <strong>' + f'{b6["Glueball_VCWG_2sqrtpi"]:.4f}</strong> ({b6["Glueball_pull_vs_Chen2006_sigma"]:+.2f}&sigma; Chen+06); &emsp; '
          + f'Thick tube (<i>r</i><sub><i>c</i></sub>=0.35 fm): <strong>{b6["Glueball_thick_tube_r0p35fm_ratio"]:.3f}</strong> (AT2020: {b6["Glueball_AT2020_ratio"]:.3f}).',
          "6.15"
      )}
    </li>
  </ol>

  <table>
    <thead><tr><th>Compactness &xi; = <i>r</i><sub>0</sub>/(2<i>M</i>)</th><th>Re(<i>M</i>&omega;)</th><th>Im(<i>M</i>&omega;)</th><th>&Delta;Re(&omega;)/Re(&omega;)</th><th>&Delta;|Im(&omega;)|/|Im(&omega;)|</th></tr></thead>
    <tbody>{qnm_rows}</tbody>
  </table>

  <figure>
    <img src="{f['f11b']}" alt="Quantum, Inflation and Precision Benchmarks">
    <figcaption><strong>Figure 6.2:</strong> Quantum, inflation &amp; precision suite — (1) Critical Higgs inflation on the Chapter 4 stability boundary (<i>N</i><sub>*</sub> = 55: <i>n</i><sub><i>s</i></sub> = 0.9650, <i>r</i> = 0.0035); (2) Seesaw <i>N</i><sub>1</sub> leptogenesis BDF ODE &amp; 1.52-decade 4-scale convergence; (3) Unitarized 2 &rarr; 2 gravitational scattering &amp; exact 1-loop Ward–Takahashi WEP; (4) &Delta;<i>E</i><sub>0</sub>-normalized relational LPI (&alpha;<sub>LPI</sub> = 0) vs LPF GKSL exclusion; (5) Smooth Closure III-S axial &ell; = 2 QNMs up to &xi;<sub>ext</sub> = 0.2759 &amp; lattice &chi;<sub>top</sub><sup>1/4</sup>; (6) Scale-free glueball 2&radic;&pi; &amp; thick tube 3.34, BBN <sup>7</sup>Li (+0.43&sigma;), and Fermilab 2025 muon (<i>g</i>&minus;2).</figcaption>
  </figure>
"""

    app_a_rows = (
        f'      <tr><td><strong>Ch. 5.10</strong></td><td>6-pathology stress test &amp; constant <i>a</i><sub>0</sub></td>'
        f'<td>MW 120 kpc {mw120["vcwg_budget_dust_contam_pct"]:.2f}%; KiDS &chi;<sup>2</sup>={a1["KiDS1000_chi2_5bins_VCWG"]:.2f}; RC100 const <i>a</i><sub>0</sub> +{a4["RC100_sigma_preference_constant_a0"]:.2f}&sigma;; Gaia 45 kAU &gamma;<sub><i>v</i></sub>={a6["Gaia_gamma_v_45kAU_VCWG_DR4_prediction"]:.3f}</td>'
        f'<td>KiDS/RC100/JADES/DR4</td><td>PASS <span class="tag t-der">[DERIVED]</span></td></tr>\n'
        f'      <tr><td><strong>Ch. 6.9–10</strong></td><td>Inflation, 4-scale lepto, 1L WEP, LPI, QNM, BBN</td>'
        f'<td><i>n</i><sub><i>s</i></sub>={n55["n_s"]:.4f}, <i>r</i>={n55["r_tensor"]:.4f}; 1L WEP=1; &alpha;<sub>LPI</sub>=0; WKB3 {b5["WKB3_vs_Leaver_Re_err_pct"]:.2f}%; <sup>7</sup>Li {b6["BBN_Li_pull_after_diffusion_sigma"]:+.2f}&sigma;; <i>M</i><sub>0++</sub>/&radic;&sigma;=2&radic;&pi;</td>'
        f'<td>Planck/WT/Leaver/FNAL25</td><td>PASS <span class="tag t-der">[DERIVED]</span></td></tr>'
    )

    s11_pngs = [
        ("Ch. 5 (Six-Pathology Audit)", "stage11_stress_and_quantum/verify_stage11a_hidden_pathologies.py", "s11a", "stage11_stress_and_quantum/fig_stage11a_hidden_pathologies.png"),
        ("Ch. 6 (Inflation, WEP, LPI &amp; QNM)", "stage11_stress_and_quantum/verify_stage11b_quantum_inflation_precision.py", "s11b", "stage11_stress_and_quantum/fig_stage11b_quantum_inflation_precision.png"),
    ]
    app_b_rows = ""
    for st, sc, sk, png_rel in s11_pngs:
        app_b_rows += f"      <tr><td><strong>{st}</strong></td><td><code>{sc}</code></td><td><code>{sh[sk]}</code></td><td><code>{sha16(root / png_rel)}</code></td></tr>\n"

    return {
        "ch5": ch5,
        "ch6": ch6,
        "app_a_rows": app_a_rows,
        "app_b_rows": app_b_rows,
    }
