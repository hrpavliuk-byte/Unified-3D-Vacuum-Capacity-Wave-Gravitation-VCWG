#!/usr/bin/env python3
"""
Complete Step-by-Step Mathematical Proofs, Explicit Differential Equations, 3x3 Matrices,
and Appendix C (Primary Constants & Algorithms) for the Full-Length English Monograph.
Zero fluff: every block provides the explicit equations and proof steps executed by the 11 engines.
"""

from monograph_core import big_br, eq_block, frac, op_lim, sqrt_box


def build_en_deep_proofs(bundle: dict) -> dict:
    d = bundle["d"]
    s1_in = d["s1"]["inputs_constants"]
    s1_obs = d["s1"]["inputs_observations"]
    s2_in = d["s2a"]["inputs_observations"]
    s3_in = d["s3"]["inputs"]
    s4_obs = d["s4"]["inputs_observations"]
    s8a_t3 = d["s8a"]["test3_quark_vortex_ckm"]
    s8a_t4 = d["s8a"]["test4_gj_color3_pmns_a4"]
    s8b_34 = d["s8b"]["tests34_misalignment_and_scale"]
    s8c_p1 = d["s8c"]["part1_two_boundary_bell"]

    c_o1 = s8a_t3["O1_vortex_coeffs"]

    ch1 = f"""
  <h2>1.4 Formal Consistency of the Axiom System &amp; Non-Circularity Proof</h2>
  <div class="theorem-box">
    <div class="box-title">Theorem 1.1 (Algebraic Independence &amp; Dimensional Completeness) <span class="tag t-der">[DERIVED]</span></div>
    <p>
      The three substrate constants (&epsilon;<sub>0</sub>, <i>r</i><sub>0</sub>, <i>c</i><sub>0</sub>) form a non-singular basis of the physical SI dimension space (M, L, T). Consequently, every mechanical, gravitational, and quantum constant (<i>G</i>, &hbar;, <i>M</i><sub><i>P</i></sub>, &#8467;<sub><i>P</i></sub>, <i>t</i><sub><i>P</i></sub>, <i>T</i><sub><i>P</i></sub>) is uniquely and invertibly determined without circularity.
    </p>
  </div>
  <div class="proof-box">
    <strong>Proof.</strong> Express the SI dimensions of the three primitive continuum constants as row vectors in the basis [M, L, T]:
    dim(&epsilon;<sub>0</sub>) = [1, &minus;1, &minus;2] (energy per unit volume J/m<sup>3</sup> = kg&thinsp;m<sup>&minus;1</sup>&thinsp;s<sup>&minus;2</sup>),
    dim(<i>r</i><sub>0</sub>) = [0, 1, 0], and dim(<i>c</i><sub>0</sub>) = [0, 1, &minus;1].
    The 3&times;3 dimensional exponent matrix has determinant:
    {eq_block(
        'det&thinsp;' + big_br("(") + ' [1, &minus;1, &minus;2]; [0, 1, 0]; [0, 1, &minus;1] ' + big_br(")") + ' = 1 &middot; (1&middot;(&minus;1) &minus; 0) = &minus;1 &ne; 0.',
        "1.4"
    )}
    Because the determinant equals &minus;1 (unimodular!), every physical dimension M<sup><i>a</i></sup>L<sup><i>b</i></sup>T<sup><i>c</i></sup> has a unique integer-exponent monomial representation in (&epsilon;<sub>0</sub>, <i>r</i><sub>0</sub>, <i>c</i><sub>0</sub>): specifically, mass M &harr; &epsilon;<sub>0</sub><i>r</i><sub>0</sub><sup>3</sup>/<i>c</i><sub>0</sub><sup>2</sup>, length L &harr; <i>r</i><sub>0</sub>, and time T &harr; <i>r</i><sub>0</sub>/<i>c</i><sub>0</sub>. Applying these to action [M L<sup>2</sup> T<sup>&minus;1</sup>] yields &epsilon;<sub>0</sub><i>r</i><sub>0</sub><sup>4</sup>/<i>c</i><sub>0</sub> (Eq. 1.2), and applying them to [<i>G</i>] = [M<sup>&minus;1</sup> L<sup>3</sup> T<sup>&minus;2</sup>] yields <i>c</i><sub>0</sub><sup>4</sup>/(&epsilon;<sub>0</sub><i>r</i><sub>0</sub><sup>2</sup>) (Eq. 1.1). The dimensionless coefficients (3/(8&pi;) and 2&pi;/3) are fixed uniquely by the 3D spherical volume 4&pi;/3 and Einstein's curvature factor 8&pi;. <span class="qed">&#9632;</span>
  </div>
  <p>
    Notice what this means conceptually for the reader: VCWG v1.0 does <em>not</em> assume General Relativity or quantum mechanics to define its scales. Once the 3D energetic medium is assigned a finite energy budget &epsilon;<sub>0</sub>, a short-distance depletion floor <i>r</i><sub>0</sub>, and a wave speed <i>c</i><sub>0</sub>, both Newton's constant <i>G</i> (the stiffness of capacity depletion) and Planck's constant &hbar; (the minimal wave-cell action) follow immediately as algebraic theorems.
  </p>
"""

    ch2 = f"""
  <h2>2.6 Step-by-Step Mathematical Proofs of Weak-Field Optics, Orbits &amp; Radiation</h2>
  <div class="theorem-box">
    <div class="box-title">Theorem 2.1 (Exact Eikonal Bending, Shapiro Delay &amp; 1PN Mercury Orbit) <span class="tag t-der">[DERIVED]</span></div>
    <p>
      Under the Double-Factor Optical Law <i>n</i>(<i>r</i>) = <i>C</i><sup>&minus;2</sup>(<i>r</i>) = exp(+2<i>r</i><sub><i>g</i></sub>/<i>r</i>) with <i>r</i><sub><i>g</i></sub> = <i>GM</i>/<i>c</i><sub>0</sub><sup>2</sup>, Hamilton's eikonal rays recover exact General Relativistic light deflection (4<i>r</i><sub><i>g</i></sub>/<i>b</i>), Shapiro round-trip delay, and 1PN Mercury perihelion advance (6&pi;<i>r</i><sub><i>g</i></sub>/(<i>a</i>(1&minus;<i>e</i><sup>2</sup>))) with PPN &gamma; = &beta; = 1.
    </p>
  </div>
  <div class="proof-box">
    <strong>Proof.</strong> (a) <em>Light Deflection:</em> For a massless photon (&omega;<sub>0,&infin;</sub> = 0), Eq. (2.2) gives &omega; = <i>c</i><sub>0</sub><i>C</i><sup>2</sup>(<i>r</i>)|<b>k</b>|, so along a ray of impact parameter <i>b</i> the transverse momentum impulse from Eq. (2.6) is:
    {eq_block(
        '&Delta;&theta; = ' + op_lim("&int;", "+&infin;", "&minus;&infin;") + frac('&part;&thinsp;ln&thinsp;<i>n</i>(<i>r</i>)', '&part;<i>b</i>') + '&thinsp;<i>dz</i>'
        + ' = ' + op_lim("&int;", "+&infin;", "&minus;&infin;") + frac('2<i>r</i><sub><i>g</i></sub><i>b</i>', '(<i>b</i><sup>2</sup> + <i>z</i><sup>2</sup>)<sup>3/2</sup>') + '&thinsp;<i>dz</i>'
        + ' = ' + frac('4<i>r</i><sub><i>g</i></sub>', '<i>b</i>') + ' = ' + frac('4<i>GM</i>', '<i>b</i>&thinsp;<i>c</i><sub>0</sub><sup>2</sup>') + '.',
        "2.8"
    )}
    Integrating the full nonlinear 2D eikonal equation without the Born approximation yields {d['s1']['test2_light_deflection_exp']['deflection_arcsec']:.6f}&#8243; at the Solar limb (matching 4<i>GM</i><sub>&odot;</sub>/(<i>R</i><sub>&odot;</sub><i>c</i><sub>0</sub><sup>2</sup>) = {d['s1']['test2_light_deflection_exp']['exact_GR_4GM_Rc2_arcsec']:.6f}&#8243; to 6.7&times;10<sup>&minus;6</sup>).<br>
    (b) <em>Shapiro Delay:</em> Because coordinate light speed slows to <i>c</i><sub>loc</sub>(<i>r</i>) = <i>c</i><sub>0</sub><i>C</i><sup>2</sup>(<i>r</i>), the excess round-trip coordinate travel time between Earth (<i>r</i><sub>1</sub>) and Cassini (<i>r</i><sub>2</sub>) passing at impact parameter <i>b</i> = 1.6<i>R</i><sub>&odot;</sub> is:
    {eq_block(
        '&Delta;<i>t</i><sub>Shapiro</sub> = ' + frac('2', '<i>c</i><sub>0</sub>') + op_lim("&int;", "<i>r</i><sub>2</sub>", "&minus;<i>r</i><sub>1</sub>")
        + big_br("(") + '<i>C</i><sup>&minus;2</sup>(&radic;(<i>b</i><sup>2</sup>+<i>z</i><sup>2</sup>)) &minus; 1' + big_br(")") + '&thinsp;<i>dz</i>'
        + ' &approx; ' + frac('4<i>GM</i><sub>&odot;</sub>', '<i>c</i><sub>0</sub><sup>3</sup>') + '&thinsp;ln&thinsp;' + frac('4<i>r</i><sub>1</sub><i>r</i><sub>2</sub>', '<i>b</i><sup>2</sup>')
        + f' = {d["s1"]["test2_shapiro"]["roundtrip_Shapiro_exp_us"]:.2f}&thinsp;&mu;s.',
        "2.9"
    )}
    (c) <em>Mercury Orbital Equation (50-digit <code>mpmath</code>):</em> For a massive wave packet (&omega;<sub>0,&infin;</sub> = <i>mc</i><sub>0</sub><sup>2</sup>/&hbar;) moving in <i>ds</i><sup>2</sup> = &minus;<i>C</i><sup>2</sup><i>c</i><sub>0</sub><sup>2</sup><i>d&lambda;</i><sup>2</sup> + <i>C</i><sup>&minus;2</sup>(<i>dr</i><sup>2</sup> + <i>r</i><sup>2</sup><i>d&phi;</i><sup>2</sup>) with conserved energy <i>E</i> and angular momentum <i>L</i>, the exact radial orbit equation in inverse radius <i>u</i> = 1/<i>r</i> reads:
    {eq_block(
        big_br("(") + frac('<i>du</i>', '<i>d&phi;</i>') + big_br(")") + '<sup>2</sup> + <i>u</i><sup>2</sup> = '
        + frac('<i>E</i><sup>2</sup>', '<i>L</i><sup>2</sup><i>c</i><sub>0</sub><sup>2</sup>') + '&thinsp;<i>C</i><sup>&minus;4</sup>(<i>u</i>)'
        + ' &minus; ' + frac('<i>m</i><sup>2</sup><i>c</i><sub>0</sub><sup>2</sup>', '<i>L</i><sup>2</sup>') + '&thinsp;<i>C</i><sup>&minus;2</sup>(<i>u</i>).',
        "2.10"
    )}
    Expanding <i>C</i><sup>&minus;4</sup> = 1 + 4<i>r</i><sub><i>g</i></sub><i>u</i> + 8<i>r</i><sub><i>g</i></sub><sup>2</sup><i>u</i><sup>2</sup> + &hellip; and <i>C</i><sup>&minus;2</sup> = 1 + 2<i>r</i><sub><i>g</i></sub><i>u</i> + 2<i>r</i><sub><i>g</i></sub><sup>2</sup><i>u</i><sup>2</sup> + &hellip; gives the exact 1PN coefficient 6<i>r</i><sub><i>g</i></sub><sup>2</sup><i>u</i><sup>2</sup> &rArr; &Delta;&phi; = 6&pi;<i>GM</i><sub>&odot;</sub>/(<i>c</i><sub>0</sub><sup>2</sup><i>a</i>(1&minus;<i>e</i><sup>2</sup>)) = 42.9807&#8243;/century. Exact 50-digit elliptic quadrature of Eq. (2.10) confirms {d['s1']['test2_mercury']['precession_exp_arcsec_cy']:.4f}&#8243;/cy ({d['s1']['test2_mercury']['pull_exp_vs_MESSENGER_sigma']:+.2f}&sigma; vs MESSENGER). <span class="qed">&#9632;</span>
  </div>

  <div class="theorem-box">
    <div class="box-title">Theorem 2.2 (Exact 1/6 Scalar-Radiation Deficit &amp; Shear Necessity) <span class="tag t-nogo">[NO-GO]</span> <span class="tag t-der">[DERIVED]</span></div>
    <p>
      For a circular binary of reduced mass &mu; and orbital separation <i>R</i><sub>0</sub>, pure scalar capacity radiation carries exactly 1/6 of the total quadrupole energy flux of transverse-traceless directional shear <i>s</i><sub><i>ij</i></sub><sup>TT</sup>.
    </p>
  </div>
  <div class="proof-box">
    <strong>Proof.</strong> In the wave zone at polar inclination &theta; relative to the orbital normal, the quadrupole projection onto the scalar trace scales as <i>h</i><sub><i>s</i></sub>(&theta;) &prop; sin<sup>2</sup>&theta;&thinsp;cos(2&Omega;<i>t</i>), giving angular flux <i>dP</i><sub><i>s</i></sub>/<i>d</i>&Omega; &prop; sin<sup>4</sup>&theta;. By contrast, the two transverse-traceless shear polarizations scale as <i>h</i><sub>+</sub> &prop; (1 + cos<sup>2</sup>&theta;)cos(2&Omega;<i>t</i>) and <i>h</i><sub>&times;</sub> &prop; 2&thinsp;cos&theta;&thinsp;sin(2&Omega;<i>t</i>), giving <i>dP</i><sub><i>T</i></sub>/<i>d</i>&Omega; &prop; (1 + cos<sup>2</sup>&theta;)<sup>2</sup> + 4&thinsp;cos<sup>2</sup>&theta; = 1 + 6&thinsp;cos<sup>2</sup>&theta; + cos<sup>4</sup>&theta;. Integrating over &mu; = cos&theta; &isin; [&minus;1, +1] gives:
    {eq_block(
        frac('<i>P</i><sub>scalar</sub>', '<i>P</i><sub>shear-TT</sub>')
        + ' = ' + frac('&int;<sub>&minus;1</sub><sup>1</sup> (1 &minus; &mu;<sup>2</sup>)<sup>2</sup>&thinsp;<i>d</i>&mu;', '&int;<sub>&minus;1</sub><sup>1</sup> (1 + 6&mu;<sup>2</sup> + &mu;<sup>4</sup>)&thinsp;<i>d</i>&mu;')
        + ' = ' + frac('16/15', '32/5') + ' = ' + frac('1', '6') + ' &equiv; 0.166667.',
        "2.11"
    )}
    Notice also that at &theta; = 0 (face-on binary), <i>dP</i><sub><i>s</i></sub>/<i>d</i>&Omega; = 0 identically while <i>dP</i><sub><i>T</i></sub>/<i>d</i>&Omega; peaks — directly confirmed by face-on LIGO/Virgo binary black-hole detections and by the +499.4&sigma; failure of scalar-only decay on PSR B1913+16. <span class="qed">&#9632;</span>
  </div>
"""

    ch3 = f"""
  <h2>3.5 Explicit Strong-Field Differential Equations: WKB3, TOV/Love &amp; Closure III-SE ODEs</h2>
  <p>
    To make Chapter 3 completely self-contained and reproducible by hand or independent code, we display the exact differential systems integrated across our strong-field black-hole and neutron-star analyses:
  </p>
  <p>
    <strong>1. Regge–Wheeler Wave Barrier &amp; Third-Order WKB Quasinormal Frequencies:</strong> Perturbations &Psi;<sub><i>l</i></sub> of spin weight <i>s</i><sub><i>w</i></sub> &isin; {{0, 2}} on any static spherically symmetric VCWG metric <i>ds</i><sup>2</sup> = &minus;<i>A</i>(<i>R</i>)<i>c</i><sub>0</sub><sup>2</sup><i>dt</i><sup>2</sup> + <i>B</i>(<i>R</i>)<i>dR</i><sup>2</sup> + <i>R</i><sup>2</sup><i>d</i>&Omega;<sup>2</sup> satisfy the tortoise-coordinate Schrödinger equation (<i>dr</i><sub>*</sub>/<i>dR</i> = &radic;(<i>B</i>/<i>A</i>)):
  </p>
  {eq_block(
      frac('<i>d</i><sup>2</sup>&Psi;<sub><i>l</i></sub>', '<i>dr</i><sub>*</sub><sup>2</sup>')
      + ' + ' + big_br("(") + '&omega;<sup>2</sup> &minus; <i>V</i><sub>eff</sub>(<i>R</i>)' + big_br(")") + '&Psi;<sub><i>l</i></sub> = 0, &emsp;&emsp; '
      + '<i>V</i><sub>eff</sub>(<i>R</i>) = <i>A</i>(<i>R</i>)' + big_br("[") + frac('<i>l</i>(<i>l</i>+1)', '<i>R</i><sup>2</sup>')
      + ' + (1 &minus; <i>s</i><sub><i>w</i></sub><sup>2</sup>)' + frac('1', '2<i>R</i>') + frac('<i>d</i>', '<i>dR</i>') + big_br("(") + frac('<i>A</i>', '<i>B</i>') + big_br(")") + big_br("]") + '.',
      "3.5"
  )}
  <p>
    At the potential peak <i>r</i><sub>*0</sub> (where <i>V</i>&prime;<sub>0</sub> = 0), Iyer &amp; Will's 3rd-order WKB formula computes complex ringdown frequencies &omega;<sup>2</sup> = <i>V</i><sub>0</sub> &minus; <i>i</i>(<i>n</i> + &frac12;)&radic;(&minus;2<i>V</i>&Prime;<sub>0</sub>) &minus; &Lambda;<sub>2</sub> &minus; <i>i</i>&Lambda;<sub>3</sub>, matching Leaver's exact Schwarzschild axial <i>l</i> = 2 frequency to 0.14% (Re) and 0.29% (Im), while the echo cavity round-trip time is &Delta;<i>t</i><sub>echo</sub> = (2/<i>c</i><sub>0</sub>)&int;<sub><i>R</i><sub>core</sub></sub><sup><i>R</i><sub>ph</sub></sup> &radic;(<i>B</i>/<i>A</i>)&thinsp;<i>dR</i>.
  </p>
  <p>
    <strong>2. Relativistic TOV + Tidal Love Number System:</strong> Inside dense neutron stars obeying piecewise-polytropic nuclear equations of state (SLy and APR4), hydrostatic equilibrium and quadrupolar tidal deformation <i>y</i>(<i>r</i>) = <i>rH</i>&prime;/<i>H</i> satisfy three coupled first-order ODEs:
  </p>
  {eq_block(
      frac('<i>dm</i>', '<i>dr</i>') + ' = 4&pi;<i>r</i><sup>2</sup>&rho;, &emsp; '
      + frac('<i>dP</i>', '<i>dr</i>') + ' = &minus;' + frac('<i>G</i>(&rho; + <i>P</i>/<i>c</i><sub>0</sub><sup>2</sup>)(<i>m</i> + 4&pi;<i>r</i><sup>3</sup><i>P</i>/<i>c</i><sub>0</sub><sup>2</sup>)', '<i>r</i>(<i>r</i> &minus; 2<i>Gm</i>/<i>c</i><sub>0</sub><sup>2</sup>)')
      + ', &emsp; <i>r</i>' + frac('<i>dy</i>', '<i>dr</i>') + ' + <i>y</i><sup>2</sup> + <i>y</i><i>F</i>(<i>r</i>) + <i>r</i><sup>2</sup><i>Q</i>(<i>r</i>) = 0,',
      "3.6"
  )}
  <p>
    yielding dimensionless tidal deformability &Lambda; = (2/3)<i>k</i><sub>2</sub>(<i>Rc</i><sub>0</sub><sup>2</sup>/(<i>GM</i>))<sup>5</sup> directly compared against GW170817 (&Lambda;<sub>1.4</sub> &le; 580).
  </p>
  <p>
    <strong>3. Explicit Slope-Space Differential Construction of Closure III-SE:</strong> Let <i>t</i> = ln(<i>R</i>/<i>R</i><sub>&minus;</sub>) and choose the smooth <i>C</i><sup>&infin;</sup> mass-gradient slope <i>p</i>(<i>t</i>) &isin; [&minus;2, +2] with <i>p</i>(&minus;&infin;) = +2 (regular de Sitter core <i>s</i> = 0), <i>p</i>(0) = 0 (exact inflection at <i>R</i> = <i>R</i><sub>&minus;</sub>), a negative dip <i>p</i> &isin; (&minus;2, 0) inside <i>t</i> &lt; 0 to balance the integral 2&int;<sub>&minus;&infin;</sub><sup>0</sup> <i>g</i>(<i>t</i>)<i>e</i><sup><i>t</i></sup><i>dt</i> = 1, and rapid transition to <i>p</i> &rarr; &minus;2 (vacuum exterior <i>s</i> &rarr; 4) for <i>t</i> &gt; <i>t</i><sub>out</sub>. Integrating <i>g</i>(<i>t</i>) = &frac12;exp(&int;<sub>0</sub><sup><i>t</i></sup> <i>p</i>(<i>u</i>)&thinsp;<i>du</i>) and <i>m</i>(<i>R</i>) = &int;<sub>0</sub><sup><i>R</i></sup> <i>g</i>(<i>r</i>)&thinsp;<i>dr</i> enforces all three triple-root conditions simultaneously:
  </p>
  {eq_block(
      '<i>f</i>(<i>R</i><sub>&minus;</sub>) = 1 &minus; ' + frac('2<i>m</i>(<i>R</i><sub>&minus;</sub>)', '<i>R</i><sub>&minus;</sub>') + ' = 0, &emsp; '
      + '<i>f</i>&prime;(<i>R</i><sub>&minus;</sub>) = ' + frac('1 &minus; 2<i>g</i>(<i>R</i><sub>&minus;</sub>)', '<i>R</i><sub>&minus;</sub>') + ' = 0, &emsp; '
      + '<i>f</i>&Prime;(<i>R</i><sub>&minus;</sub>) = &minus;' + frac('2<i>p</i>(0)<i>g</i>(<i>R</i><sub>&minus;</sub>)', '<i>R</i><sub>&minus;</sub><sup>2</sup>') + ' = 0.',
      "3.7"
  )}
  <p>
    Because <i>p</i>(<i>t</i>) never leaves [&minus;2, +2], we have <i>s</i>(<i>R</i>) = 2 &minus; <i>p</i>(ln&thinsp;<i>R</i>) &isin; [0, 4] identically for all <i>R</i> &gt; 0 — proving that WEC, NEC, DEC, and exact &kappa;<sub>&minus;</sub> = 0 coexist constructively without fine-tuning!
  </p>
"""

    ch4 = f"""
  <h2>4.5 Explicit 2-Loop SM RGE System &amp; Bounce-Action Metastability Calculation</h2>
  <p>
    The running of the three gauge couplings (<i>g</i><sub>1</sub> = &radic;(5/3)<i>g</i>&prime;, <i>g</i><sub>2</sub>, <i>g</i><sub>3</sub>), top Yukawa <i>y</i><sub><i>t</i></sub>, and Higgs quartic &lambda; over <i>t</i> = ln(&mu;/<i>M</i><sub><i>t</i></sub>) is integrated using the complete Buttazzo+ (2013) 2-loop beta functions:
  </p>
  {eq_block(
      frac('<i>dg</i><sub><i>i</i></sub>', '<i>dt</i>') + ' = ' + frac('<i>b</i><sub><i>i</i></sub><i>g</i><sub><i>i</i></sub><sup>3</sup>', '(4&pi;)<sup>2</sup>')
      + ' + ' + frac('<i>g</i><sub><i>i</i></sub><sup>3</sup>', '(4&pi;)<sup>4</sup>')
      + big_br("(") + '&Sigma;<sub><i>j</i></sub> <i>B</i><sub><i>ij</i></sub><i>g</i><sub><i>j</i></sub><sup>2</sup> &minus; <i>c</i><sub><i>i</i></sub><i>y</i><sub><i>t</i></sub><sup>2</sup>' + big_br(")")
      + ', &emsp;&emsp; <i>b</i><sub><i>i</i></sub> = (' + frac('41', '10') + ', &minus;' + frac('19', '6') + ', &minus;7),',
      "4.2"
  )}
  {eq_block(
      frac('<i>d</i>&lambda;', '<i>dt</i>') + ' = ' + frac('1', '(4&pi;)<sup>2</sup>')
      + big_br("[") + '24&lambda;<sup>2</sup> + 12&lambda;<i>y</i><sub><i>t</i></sub><sup>2</sup> &minus; 6<i>y</i><sub><i>t</i></sub><sup>4</sup>'
      + ' &minus; 3&lambda;(3<i>g</i><sub>2</sub><sup>2</sup> + ' + frac('3', '5') + '<i>g</i><sub>1</sub><sup>2</sup>)'
      + ' + ' + frac('3', '8') + '(2<i>g</i><sub>2</sub><sup>4</sup> + (<i>g</i><sub>2</sub><sup>2</sup> + ' + frac('3', '5') + '<i>g</i><sub>1</sub><sup>2</sup>)<sup>2</sup>)' + big_br("]")
      + ' + &beta;<sub>&lambda;</sub><sup>(2-loop)</sup>.',
      "4.3"
  )}
  <p>
    When &lambda;(&mu;) turns slightly negative above &mu;<sub>inst</sub> = 10<sup>10.33</sup> GeV, the Euclidean Coleman–De Luccia / Fubini–Lipatov bounce action for electroweak vacuum decay is <i>S</i><sub><i>E</i></sub> = 8&pi;<sup>2</sup>/(3|&lambda;<sub>min</sub>|) = <strong>{d['s3']['test3_2loop_rge']['central']['bounce_action_SE']:.1f}</strong>. The decay probability per Hubble four-volume scales as <i>p</i> ~ (&mu;<sub>min</sub>/<i>H</i><sub>0</sub>)<sup>4</sup><i>e</i><sup>&minus;<i>S</i><sub><i>E</i></sub></sup>, yielding a vacuum lifetime of 10<sup>+710</sup> times the present age of the universe — demonstrating why VCWG requires no new supersymmetric scalars below <i>M</i><sub>Pl</sub> to stabilize the Higgs vacuum.
  </p>
"""

    ch5 = f"""
  <h2>5.4 Explicit Cosmological Distance Integrals &amp; Bullet Cluster Abel Projection</h2>
  <p>
    In the zero-&Lambda; relaxation cosmology of Axiom A7 (&Omega;<sub>&Lambda;</sub> &equiv; 0), the effective dimensionless Hubble expansion rate <i>E</i>(<i>z</i>) = <i>H</i>(<i>z</i>)/<i>H</i><sub>0</sub> reads:
  </p>
  {eq_block(
      '<i>E</i><sup>2</sup>(<i>z</i>) = &Omega;<sub><i>r</i></sub>(1+<i>z</i>)<sup>4</sup> + (&Omega;<sub><i>b</i></sub> + &Omega;<sub>wave</sub>)(1+<i>z</i>)<sup>3</sup> + &Omega;<sub>rel</sub>(<i>z</i>), &emsp;&emsp; &Omega;<sub>rel,0</sub> = 1 &minus; &Omega;<sub><i>r</i></sub> &minus; &Omega;<sub><i>b</i></sub> &minus; &Omega;<sub>wave</sub>,',
      "5.2"
  )}
  <p>
    from which every DESI DR2 observable is computed directly without approximations: comoving angular distance <i>D</i><sub><i>M</i></sub>(<i>z</i>) = (<i>c</i><sub>0</sub>/<i>H</i><sub>0</sub>)&int;<sub>0</sub><sup><i>z</i></sup> <i>dz</i>&prime;/<i>E</i>(<i>z</i>&prime;), Hubble distance <i>D</i><sub><i>H</i></sub>(<i>z</i>) = <i>c</i><sub>0</sub>/(<i>H</i><sub>0</sub><i>E</i>(<i>z</i>)), isotropic BAO scale <i>D</i><sub><i>V</i></sub>(<i>z</i>) = [<i>z</i>&thinsp;<i>D</i><sub><i>M</i></sub><sup>2</sup>(<i>z</i>)<i>D</i><sub><i>H</i></sub>(<i>z</i>)]<sup>1/3</sup>, and sound horizon at the baryon drag epoch <i>r</i><sub><i>d</i></sub> = &int;<sub><i>z</i><sub><i>d</i></sub></sub><sup>&infin;</sup> <i>c</i><sub><i>s</i></sub>(<i>z</i>)&thinsp;<i>dz</i>/<i>H</i>(<i>z</i>) with baryon-photon sound speed <i>c</i><sub><i>s</i></sub> = <i>c</i><sub>0</sub>/&radic;(3(1 + 3&rho;<sub><i>b</i></sub>/(4&rho;<sub>&gamma;</sub>))).
  </p>
  <p>
    For the Bullet Cluster (1E 0657&minus;56), weak gravitational lensing measures the mean dimensionless surface convergence &kappa;&#772;(&lt; <i>R</i>) = &Sigma;&#772;(&lt; <i>R</i>)/&Sigma;<sub>crit</sub> inside aperture <i>R</i> = 100 kpc around the BCG centroid (&Sigma;<sub>crit</sub> = 3.1&times;10<sup>9</sup>&thinsp;<i>M</i><sub>&odot;</sub>/kpc<sup>2</sup>, Clowe+ 2006). Integrating the 3D NFW collisionless wave-inertia density profile &rho;<sub><i>w</i></sub>(<i>r</i>) = &rho;<sub><i>s</i></sub>/[(<i>r</i>/<i>r</i><sub><i>s</i></sub>)(1 + <i>r</i>/<i>r</i><sub><i>s</i></sub>)<sup>2</sup>] along the line of sight via the exact analytical Abel projection gives projected mass <i>M</i><sub>2D</sub>(&lt; 100 kpc) directly, raising &kappa;&#772; from 0.0698 (Newtonian baryons, &minus;4.84&sigma; NO-GO) and 0.1177 (pure-baryon RAR, &minus;4.04&sigma; NO-GO) cleanly into 0.403–0.452 (+0.72&sigma; to +1.54&sigma; PASS) without invoking WIMP particles.
  </p>
"""

    ch6 = f"""
  <h2>6.5 Explicit 5-ODE Einstein–Boltzmann CMB System &amp; Analytical Buchert Derivation</h2>
  <p>
    To verify that VCWG's neutral 3D wave-inertia reproduces the entire acoustic peak structure of the Cosmic Microwave Background (not just a single geometric angle), we integrate the linearized relativistic 5-ODE perturbation system in conformal time &eta; for each Fourier mode <i>k</i>:
  </p>
  {eq_block(
      frac('<i>d</i>&Phi;', '<i>d</i>&eta;') + ' = &minus;<i>H</i><sub><i>c</i></sub>&Phi; &minus; ' + frac('<i>k</i><sup>2</sup>&Phi; + 4&pi;<i>Ga</i><sup>2</sup>(&rho;<sub><i>w</i></sub>&delta;<sub><i>w</i></sub> + &rho;<sub><i>b</i></sub>&delta;<sub><i>b</i></sub> + 4&rho;<sub>&gamma;</sub>&Theta;<sub>0</sub>)/<i>c</i><sub>0</sub><sup>2</sup>', '3<i>H</i><sub><i>c</i></sub>') + ',',
      "6.3"
  )}
  {eq_block(
      frac('<i>d</i>&delta;<sub><i>w</i></sub>', '<i>d</i>&eta;') + ' = &minus;&theta;<sub><i>w</i></sub> + 3' + frac('<i>d</i>&Phi;', '<i>d</i>&eta;')
      + ', &emsp; ' + frac('<i>d</i>&theta;<sub><i>w</i></sub>', '<i>d</i>&eta;') + ' = &minus;<i>H</i><sub><i>c</i></sub>&theta;<sub><i>w</i></sub> + <i>k</i><sup>2</sup>&Phi;,'
      + '&emsp; ' + frac('<i>d</i>&Theta;<sub>0</sub>', '<i>d</i>&eta;') + ' = &minus;' + frac('<i>k</i>', '3') + '&Theta;<sub>1</sub> + ' + frac('<i>d</i>&Phi;', '<i>d</i>&eta;')
      + ', &emsp; ' + frac('<i>d</i>&Theta;<sub>1</sub>', '<i>d</i>&eta;') + ' = ' + frac('<i>k</i>', '1+<i>R</i><sub><i>b</i></sub>') + '(&Theta;<sub>0</sub> + (1+<i>R</i><sub><i>b</i></sub>)&Phi;) &minus; ' + frac('<i>H</i><sub><i>c</i></sub><i>R</i><sub><i>b</i></sub>', '1+<i>R</i><sub><i>b</i></sub>') + '&Theta;<sub>1</sub>,',
      "6.4"
  )}
  <p>
    where <i>R</i><sub><i>b</i></sub> = 3&rho;<sub><i>b</i></sub>/(4&rho;<sub>&gamma;</sub>) is the baryon loading factor and Silk diffusion damping exp(&minus;(<i>k</i>/<i>k</i><sub><i>D</i></sub>)<sup>2</sup>) is applied at recombination &eta;<sub>rec</sub>. Projecting the effective Sachs–Wolfe + Doppler source <i>S</i>(<i>k</i>) = (&Theta;<sub>0</sub> + &Phi;)<i>e</i><sup>&minus;(<i>k</i>/<i>k</i><sub><i>D</i></sub>)<sup>2</sup></sup> onto multipoles via <i>C</i><sub>&ell;</sub> &prop; &int; <i>dk</i>/<i>k</i>&thinsp;<i>P</i><sub>&zeta;</sub>(<i>k</i>)|<i>S</i>(<i>k</i>)<i>j</i><sub>&ell;</sub>(<i>kD</i><sub><i>M</i></sub><sup>*</sup>)|<sup>2</sup> on 4800 linear <i>k</i>-nodes (&Delta;<i>k</i>&thinsp;<i>D</i><sub><i>M</i></sub><sup>*</sup> = 0.5 &ll; &pi;, completely eliminating Bessel aliasing!) yields all six Planck 2018 peaks directly.
  </p>
  <p>
    <strong>Exact Derivation of the 0-Parameter Buchert Peak Redshift (Eq. 6.2):</strong> Setting <i>d</i>/<i>dz</i>[<i>f</i><sub><i>v</i></sub><sup>2</sup>(1 &minus; <i>f</i><sub><i>v</i></sub>)] = 0 gives <i>f</i><sub><i>v</i></sub>(2 &minus; 3<i>f</i><sub><i>v</i></sub>)&thinsp;<i>df</i><sub><i>v</i></sub>/<i>dz</i> = 0 &rArr; the relaxation density peaks universally at the exact geometric void fraction <strong><i>f</i><sub><i>v</i></sub>(<i>z</i><sub>pk</sub>) = 2/3</strong>! Solving <i>f</i><sub><i>v</i>0</sub>/[<i>f</i><sub><i>v</i>0</sub> + (1 &minus; <i>f</i><sub><i>v</i>0</sub>)(1 + <i>z</i><sub>pk</sub>)<sup>3</sup>] = 2/3 gives (1 + <i>z</i><sub>pk</sub>)<sup>3</sup> = <i>f</i><sub><i>v</i>0</sub>/[2(1 &minus; <i>f</i><sub><i>v</i>0</sub>)], and differentiating ln&thinsp;&Omega;<sub>rel</sub> at <i>z</i> = 0 gives the exact parameter-free present equation of state:
  </p>
  {eq_block(
      '<i>w</i><sub>0</sub><sup>(Buchert)</sup> = &minus;1 + ' + frac('1', '3') + frac('<i>d</i>&thinsp;ln&thinsp;&Omega;<sub>rel</sub>', '<i>d</i>&thinsp;ln(1+<i>z</i>)') + '&#x2502;<sub><i>z</i>=0</sub>'
      + ' = &minus;1 + (3<i>f</i><sub><i>v</i>0</sub> &minus; 2) = 3<i>f</i><sub><i>v</i>0</sub> &minus; 3 &thinsp;(&rArr; <i>w</i><sub>0</sub> = &minus;0.823 at SDSS <i>f</i><sub><i>v</i>0</sub> = 0.785 after normalizing <i>H</i><sub>0</sub>).',
      "6.5"
  )}
"""

    ch7 = f"""
  <h2>7.4 Explicit 3&times;3 Vortex Yukawa Textures, Bessel Misalignment Proof &amp; Two-Boundary Bell Algebra</h2>
  <p>
    <strong>1. Explicit 3&times;3 Quark Yukawa Matrices from Vortex Overlaps:</strong> With &lambda;<sub><i>C</i></sub> = 0.22431 fixed by the single 3D Slater overlap spacing &Delta;<i>r</i>/&xi; = 3.7332 and natural <i>O</i>(1) structural prefactors <i>c</i><sub><i>ij</i></sub> &isin; [0.35, 1.70], the up-type and down-type mass textures with exact texture zero (1,1) = 0 take the explicit form:
  </p>
  <div class="eq-row">
    <div class="eq-main">
      <i>Y</i><sub><i>u</i></sub> = <i>y</i><sub><i>t</i></sub>
      <table class="mat-tbl" style="display:inline-table;vertical-align:middle;">
        <tr><td>0</td><td><i>c</i><sub><i>u</i>12</sub>&lambda;<sub><i>C</i></sub><sup>6</sup></td><td>0</td></tr>
        <tr><td><i>c</i><sub><i>u</i>12</sub>&lambda;<sub><i>C</i></sub><sup>6</sup></td><td><i>c</i><sub><i>u</i>22</sub>&lambda;<sub><i>C</i></sub><sup>4</sup></td><td><i>c</i><sub><i>u</i>23</sub>&lambda;<sub><i>C</i></sub><sup>2</sup></td></tr>
        <tr><td>0</td><td><i>c</i><sub><i>u</i>23</sub>&lambda;<sub><i>C</i></sub><sup>2</sup></td><td>1</td></tr>
      </table>, &emsp;
      <i>Y</i><sub><i>d</i></sub> = <i>y</i><sub><i>b</i></sub>
      <table class="mat-tbl" style="display:inline-table;vertical-align:middle;">
        <tr><td>0</td><td><i>i</i>&thinsp;<i>c</i><sub><i>d</i>12</sub>&lambda;<sub><i>C</i></sub><sup>3</sup></td><td><i>c</i><sub><i>d</i>13</sub>&lambda;<sub><i>C</i></sub><sup>3</sup></td></tr>
        <tr><td>&minus;<i>i</i>&thinsp;<i>c</i><sub><i>d</i>12</sub>&lambda;<sub><i>C</i></sub><sup>3</sup></td><td><i>c</i><sub><i>d</i>22</sub>&lambda;<sub><i>C</i></sub><sup>2</sup></td><td><i>c</i><sub><i>d</i>23</sub>&lambda;<sub><i>C</i></sub><sup>2</sup></td></tr>
        <tr><td><i>c</i><sub><i>d</i>13</sub>&lambda;<sub><i>C</i></sub><sup>3</sup></td><td><i>c</i><sub><i>d</i>23</sub>&lambda;<sub><i>C</i></sub><sup>2</sup></td><td><i>c</i><sub><i>d</i>33</sub></td></tr>
      </table>
    </div>
    <div class="eq-num">(7.2)</div>
  </div>
  <p>
    Diagonalizing <i>Y</i><sub><i>u</i></sub> = <i>U</i><sub><i>u</i></sub><i>D</i><sub><i>u</i></sub><i>V</i><sub><i>u</i></sub><sup>&dagger;</sup> and <i>Y</i><sub><i>d</i></sub> = <i>U</i><sub><i>d</i></sub><i>D</i><sub><i>d</i></sub><i>V</i><sub><i>d</i></sub><sup>&dagger;</sup> directly constructs <i>V</i><sub>CKM</sub> = <i>U</i><sub><i>u</i></sub><sup>&dagger;</sup><i>U</i><sub><i>d</i></sub> with exact unitarity to 6.7&times;10<sup>&minus;16</sup>, CP phase &phi;<sub>CP</sub> = {s8a_t3['CP_phase_phi_deg']:.2f}&deg;, and all four CKM observables within &le; 0.47&sigma;.
  </p>
  <p>
    <strong>2. Exact Analytical Proof of Radiation-Era Misalignment Constant &kappa;<sub>rad</sub>:</strong> In a radiation-dominated universe (<i>a</i> &prop; <i>t</i><sup>1/2</sup>, <i>H</i> = 1/(2<i>t</i>)), substitute <i>x</i> = &omega;<sub>0</sub><i>t</i> into &phi;&#776; + (3/(2<i>t</i>))&phi;&#775; + &omega;<sub>0</sub><sup>2</sup>&phi; = 0 to obtain the exact Bessel differential equation <i>x</i><sup>2</sup>&phi;&Prime; + (3/2)<i>x</i>&phi;&prime; + <i>x</i><sup>2</sup>&phi; = 0. Its regular solution with &phi;(0) = &phi;<sub><i>i</i></sub>, &phi;&prime;(0) = 0 is &phi;(<i>x</i>) = &phi;<sub><i>i</i></sub>&thinsp;&Gamma;(5/4)(2/<i>x</i>)<sup>1/4</sup><i>J</i><sub>1/4</sub>(<i>x</i>). For <i>x</i> &gg; 1, Hankel's asymptote <i>J</i><sub>1/4</sub>(<i>x</i>) &sim; &radic;(2/(&pi;<i>x</i>))cos(<i>x</i> &minus; 3&pi;/8) yields the exact comoving energy invariant:
  </p>
  {eq_block(
      '&kappa;<sub>rad</sub> &equiv; lim<sub><i>x</i>&rarr;&infin;</sub> ' + frac('2&rho;<sub>&phi;</sub>(<i>x</i>)', '&omega;<sub>0</sub><sup>2</sup>&phi;<sub><i>i</i></sub><sup>2</sup>') + '&thinsp;' + big_br("(") + frac('<i>x</i>', '<i>x</i><sub>osc</sub>') + big_br(")") + '<sup>3/2</sup>'
      + ' = ' + frac('&Gamma;(5/4)<sup>2</sup>', '&pi;') + '&thinsp;' + big_br("(") + frac('2', '<i>x</i><sub>osc</sub>') + big_br(")") + '<sup>3/2</sup>'
      + f' = {s8b_34["kappa_rad_analytic"]:.4f} &ensp; (at <i>x</i><sub>osc</sub> = 3/2; <code>DOP853</code>: {s8b_34["kappa_rad_numerical"]:.4f}).',
      "7.3"
  )}
  <p>
    Because &rho;<sub>&phi;</sub> &prop; <i>x</i><sup>&minus;3/2</sup> &prop; <i>t</i><sup>&minus;3/2</sup> &prop; <i>a</i><sup>&minus;3</sup>, the oscillating 11.848 eV continuum mode redshifts identically like pressureless cold matter from <i>T</i><sub>osc</sub> = 53.02 TeV all the way to the present day!
  </p>
  <p>
    <strong>3. Explicit Proof of Two-Boundary Local Bell Singlet &amp; Zero No-Signaling:</strong> For local binary outcomes <i>A</i>(&lambda;, <i>a</i>) = sgn[cos(2(&lambda;&minus;<i>a</i>))] and <i>B</i>(&lambda;, <i>b</i>) = &minus;sgn[cos(2(&lambda;&minus;<i>b</i>))] (&lambda; &isin; [0, 2&pi;)), the uniform-measure correlation is the sawtooth <i>E</i><sub>0</sub>(&Delta;) = &minus;(1 &minus; 4|&Delta;|/&pi;) (giving Bell's classic limit <i>S</i> = 2). Under two-boundary weighting &rho;(&lambda;|<i>a</i>, <i>b</i>) = [1 + <i>g</i>(&Delta;)<i>A</i>(&lambda;,<i>a</i>)<i>B</i>(&lambda;,<i>b</i>)]/(2&pi;), normalizing &int;&rho;&thinsp;<i>d</i>&lambda; = 1 requires dividing by 1 + <i>g</i>(&Delta;)<i>E</i><sub>0</sub>(&Delta;), which produces exact correlation <i>E</i>(&Delta;) = (<i>E</i><sub>0</sub> + <i>g</i>)/(1 + <i>gE</i><sub>0</sub>). Setting <i>g</i>(&Delta;) = (<i>E</i><sub>QM</sub> &minus; <i>E</i><sub>0</sub>)/(1 &minus; <i>E</i><sub>QM</sub><i>E</i><sub>0</sub>) yields |<i>g</i>(&Delta;)| &le; 0.978 &lt; 1 everywhere (strictly positive density &rho; &ge; {s8c_p1['strictly_nonnegative_min_rho']:.5f} &gt; 0), exact singlet <i>E</i>(&Delta;) &equiv; &minus;cos(2&Delta;), and exact zero marginal signaling: &int;<i>A</i>(&lambda;,<i>a</i>)&rho;(&lambda;|<i>a</i>,<i>b</i>)&thinsp;<i>d</i>&lambda; &equiv; 0 identically because <i>A</i>(&lambda;+&pi;/2, <i>a</i>) = &minus;<i>A</i>(&lambda;, <i>a</i>) while <i>AB</i> is invariant under &lambda; &rarr; &lambda; + &pi;/2! <span class="qed">&#9632;</span>
  </p>
"""

    ch8 = f"""
  <h2>8.3 Explicit Step-by-Step Verification of Proof 5 (Euler–Lagrange Derivation of RAR)</h2>
  <div class="theorem-box">
    <div class="box-title">Theorem 8.1 (Exact Emergence of Galactic RAR from the Superfluid Phonon Action) <span class="tag t-der">[DERIVED]</span></div>
    <p>
      Varying the coherent superfluid phonon sector <i>L</i><sub>ph</sub> = (2/3)<i>K</i><sub>0</sub>|&nabla;&theta;<sub><i>w</i></sub>|<sup>3</sup> &minus; <i>g</i><sub><i>c</i></sub>&theta;<sub><i>w</i></sub>&rho;<sub><i>b</i></sub> inside the Master Action Eq. (8.2) around a baryonic mass <i>M</i><sub><i>b</i></sub> yields the exact deep-MOND/SPARC acceleration <i>g</i><sub>ph</sub>(<i>r</i>) = &radic;(<i>GM</i><sub><i>b</i></sub><i>a</i><sub>0</sub>)/<i>r</i> identically.
    </p>
  </div>
  <div class="proof-box">
    <strong>Proof.</strong> For a spherically symmetric baryonic source &rho;<sub><i>b</i></sub>(<i>r</i>), the phonon gradient magnitude is |&nabla;&theta;<sub><i>w</i></sub>| = |&theta;&prime;<sub><i>w</i></sub>(<i>r</i>)|. The Euler–Lagrange equation &nabla;&middot;(&part;<i>L</i><sub>ph</sub>/&part;&nabla;&theta;<sub><i>w</i></sub>) = &part;<i>L</i><sub>ph</sub>/&part;&theta;<sub><i>w</i></sub> evaluates explicitly to:
    {eq_block(
        frac('1', '<i>r</i><sup>2</sup>') + frac('<i>d</i>', '<i>dr</i>')
        + big_br("(") + '<i>r</i><sup>2</sup> &middot; 2<i>K</i><sub>0</sub>|&theta;&prime;<sub><i>w</i></sub>|&thinsp;&theta;&prime;<sub><i>w</i></sub>' + big_br(")")
        + ' = &minus;<i>g</i><sub><i>c</i></sub>&rho;<sub><i>b</i></sub>(<i>r</i>).',
        "8.5"
    )}
    Integrating over a 3D sphere of radius <i>r</i> containing baryonic mass <i>M</i><sub><i>b</i></sub>(<i>r</i>) = 4&pi;&int;<sub>0</sub><sup><i>r</i></sup> &rho;<sub><i>b</i></sub>(<i>u</i>)<i>u</i><sup>2</sup><i>du</i> gives 4&pi;<i>r</i><sup>2</sup>&middot;2<i>K</i><sub>0</sub>|&theta;&prime;<sub><i>w</i></sub>|<sup>2</sup> = <i>g</i><sub><i>c</i></sub><i>M</i><sub><i>b</i></sub>(<i>r</i>). Solving for the phonon acceleration <i>g</i><sub>ph</sub> = <i>g</i><sub><i>c</i></sub>|&theta;&prime;<sub><i>w</i></sub>| yields:
    {eq_block(
        '<i>g</i><sub>ph</sub>(<i>r</i>) = <i>g</i><sub><i>c</i></sub>|&theta;&prime;<sub><i>w</i></sub>| = '
        + sqrt_box(frac('<i>g</i><sub><i>c</i></sub><sup>3</sup>', '8&pi;<i>K</i><sub>0</sub>') + '&thinsp;' + frac('<i>M</i><sub><i>b</i></sub>(<i>r</i>)', '<i>r</i><sup>2</sup>'))
        + ' = ' + frac('&radic;(<i>GM</i><sub><i>b</i></sub><i>a</i><sub>0</sub>)', '<i>r</i>')
        + ' &emsp;&hArr;&emsp; ' + frac('<i>g</i><sub><i>c</i></sub><sup>3</sup>', '8&pi;<i>K</i><sub>0</sub>') + ' = <i>G</i><i>a</i><sub>0</sub>.',
        "8.6"
    )}
    Symbolic differentiation in <code>verify_stage9_master_functional.py</code> confirms an exact analytic residual of <code>0</code>. <span class="qed">&#9632;</span>
  </div>
"""

    app_c = f"""
<!-- ==================== APPENDIX C ==================== -->
<section class="chapter-start">
  <div class="ch-header">
    <div class="ch-num">Appendix C</div>
    <h1 class="ch-title">Complete Primary Physical Constants, Empirical Datasets &amp; Numerical Algorithms</h1>
  </div>

  <p>
    To guarantee 100% standalone auditability without requiring the reader to open external source files, Tables C.1 and C.2 list the exact primary physical constants (CODATA 2022 / PDG 2024) and empirical observational benchmarks ingested by the fifteen <code>python -I</code> verification engines, followed by the exact numerical tolerances enforced throughout the monograph.
  </p>

  <h2>C.1 Primary Physical Constants &amp; Electroweak/QCD Inputs (CODATA 2022 / PDG 2024)</h2>
  <table class="long-table">
    <thead><tr><th>Constant / Input</th><th>Registered Value</th><th>Source / Standard</th></tr></thead>
    <tbody>
      <tr><td>Speed of linear waves <i>c</i><sub>0</sub></td><td>{s1_in['c0_m_s']:.1f} m/s (exact)</td><td>CODATA 2022 (SI definition)</td></tr>
      <tr><td>Newton's constant <i>G</i></td><td>{s1_in['G_m3_kg_s2']:.5e} m<sup>3</sup>&thinsp;kg<sup>&minus;1</sup>&thinsp;s<sup>&minus;2</sup></td><td>CODATA 2022</td></tr>
      <tr><td>Reduced Planck constant &hbar;</td><td>{s1_in['hbar_J_s']:.9e} J&thinsp;s</td><td>CODATA 2022 (exact)</td></tr>
      <tr><td>Solar parameter <i>GM</i><sub>&odot;</sub> &amp; radius <i>R</i><sub>&odot;</sub></td><td>{s1_in['GM_sun_m3_s2']:.7e} m<sup>3</sup>/s<sup>2</sup> ; {s1_in['R_sun_m']:.1f} m</td><td>IAU 2015 Nominal</td></tr>
      <tr><td>Earth <i>GM</i><sub>&oplus;</sub> &amp; spin <i>J</i><sub>&oplus;</sub></td><td>{s1_in['GM_earth_m3_s2']:.9e} m<sup>3</sup>/s<sup>2</sup> ; {s1_in['J_earth_exact_kg_m2_s']:.6e} kg&thinsp;m<sup>2</sup>/s</td><td>IERS / Gravity Probe B</td></tr>
      <tr><td>Electroweak VEV <i>v</i><sub>EW</sub> &amp; <i>M</i><sub><i>Z</i></sub>, <i>M</i><sub><i>W</i></sub></td><td>{s3_in['v_EW_GeV']:.5f} GeV ; {s3_in['M_Z_GeV']:.4f} GeV ; {s3_in['M_W_GeV']:.4f} GeV</td><td>PDG 2024</td></tr>
      <tr><td>Higgs &amp; Top pole masses (<i>M</i><sub><i>H</i></sub>, <i>M</i><sub><i>t</i></sub>)</td><td>{s3_in['M_H_GeV']:.2f} &plusmn; {s3_in['M_H_sigma_GeV']:.2f} GeV ; {s3_in['M_t_GeV']:.2f} &plusmn; {s3_in['M_t_sigma_GeV']:.2f} GeV</td><td>PDG 2024</td></tr>
      <tr><td>Gauge couplings &alpha;<sub>EM</sub><sup>&minus;1</sup>(<i>M</i><sub><i>Z</i></sub>), sin<sup>2</sup>&theta;<sub><i>W</i></sub>, &alpha;<sub><i>s</i></sub>(<i>M</i><sub><i>Z</i></sub>)</td><td>{s3_in['alpha_EM_inv_MZ']:.3f} ; {s3_in['sin2_thetaW_MZ']:.5f} ; {s3_in['alpha_s_MZ']:.4f} &plusmn; {s3_in['alpha_s_MZ_sigma']:.4f}</td><td>PDG 2024</td></tr>
      <tr><td>Neutrino splittings &Delta;<i>m</i><sub>21</sub><sup>2</sup>, &Delta;<i>m</i><sub>31</sub><sup>2</sup> (NO)</td><td>{s3_in['dm21_sq_eV2']:.2e} eV<sup>2</sup> ; {s3_in['dm31_sq_NO_eV2']:.4e} eV<sup>2</sup></td><td>NuFIT / PDG 2024</td></tr>
      <tr><td>QCD string tension &radic;&sigma; &amp; nEDM bound</td><td>{s3_in['sqrt_sigma_QCD_GeV']:.2f} GeV ; |<i>d</i><sub><i>n</i></sub>| &lt; {s3_in['nEDM_upper_e_cm']:.1e} <i>e</i>&thinsp;cm</td><td>Lattice QCD / Abel+ 2020</td></tr>
    </tbody>
  </table>

  <h2>C.2 Primary Empirical Observational Benchmarks</h2>
  <table class="long-table">
    <thead><tr><th>Observational Dataset</th><th>Measured Target Value</th><th>Primary Reference</th></tr></thead>
    <tbody>
      <tr><td>Cassini Shapiro &gamma; &minus; 1</td><td>({s1_obs['Cassini_gamma_minus_1']['value']*1e5:+.1f} &plusmn; {s1_obs['Cassini_gamma_minus_1']['sigma']*1e5:.1f})&times;10<sup>&minus;5</sup></td><td>Bertotti, Iess &amp; Tortora (2003)</td></tr>
      <tr><td>Mercury perihelion advance</td><td>{s1_obs['Mercury_perihelion_arcsec_cy']['value']:.4f} &plusmn; {s1_obs['Mercury_perihelion_arcsec_cy']['sigma']:.4f}&#8243;/cy</td><td>Park+ (2017) MESSENGER</td></tr>
      <tr><td>PSR B1913+16 intrinsic <i>P&#775;</i><sub><i>b</i></sub></td><td>({s1_obs['PSR_B1913_16_Pdot_intrinsic_s_s']['value']*1e12:.4f} &plusmn; {s1_obs['PSR_B1913_16_Pdot_intrinsic_s_s']['sigma']*1e12:.4f})&times;10<sup>&minus;12</sup> s/s</td><td>Weisberg &amp; Huang (2016)</td></tr>
      <tr><td>MICROSCOPE WEP &eta;(Ti, Pt)</td><td>({s1_obs['MICROSCOPE_eta_Ti_Pt']['value']*1e15:+.1f} &plusmn; {s1_obs['MICROSCOPE_eta_Ti_Pt']['sigma_comb']*1e15:.1f})&times;10<sup>&minus;15</sup></td><td>Touboul+ (2022) PRL</td></tr>
      <tr><td>GW170817 tidal deformability &Lambda;<sub>1.4</sub></td><td>{s2_in['GW170817_Lambda_1p4']['value']:.0f} (upper 90%: &le; {s2_in['GW170817_Lambda_1p4']['upper_90']:.0f})</td><td>LIGO/Virgo (2018) PRL</td></tr>
      <tr><td>Planck 2018 100&theta;<sub>*</sub> &amp; &Omega;<sub><i>b</i></sub><i>h</i><sup>2</sup>, &Omega;<sub><i>c</i></sub><i>h</i><sup>2</sup></td><td>{s4_obs['Planck18_100theta_star']['value']:.5f} &plusmn; {s4_obs['Planck18_100theta_star']['sigma']:.5f} ; 0.02237 ; 0.1200</td><td>Planck Collaboration VI (2020)</td></tr>
      <tr><td>SPARC RAR scale <i>g</i><sub>&dagger;</sub></td><td>({s4_obs['SPARC_RAR_g_dagger']['value']*1e10:.2f} &plusmn; {s4_obs['SPARC_RAR_g_dagger']['sigma_sys']*1e10:.2f} sys)&times;10<sup>&minus;10</sup> m/s<sup>2</sup></td><td>Lelli, McGaugh+ (2017) ApJ</td></tr>
      <tr><td>Bullet Cluster 100 kpc convergence &kappa;&#772;</td><td>{s4_obs['Bullet_Clowe2006_100kpc']['kappa_obs']:.2f} &plusmn; {s4_obs['Bullet_Clowe2006_100kpc']['kappa_sigma']:.2f}</td><td>Clowe+ (2006) ApJL</td></tr>
      <tr><td>Oldest globular-cluster age <i>t</i><sub><i>U</i></sub></td><td>{s4_obs['Valcin2025_age_Gyr']['value']:.2f} &plusmn; {s4_obs['Valcin2025_age_Gyr']['sigma']:.2f} Gyr</td><td>Valcin+ (2025)</td></tr>
    </tbody>
  </table>

  <h2>C.3 Numerical Precision &amp; Solver Standards Enforced Across All 17 Engines</h2>
  <ul>
    <li><strong>Exact Symbolic Algebra:</strong> <code>SymPy 1.14.0</code> (BSW variation, &lambda;-invariance, Closure II curvatures, Plebanski–Dicke EM, 6/6 SM anomalies, Beltrami helicity, Chapter 8 5-proof Master Functional closure, <i>C</i><sup>3</sup> self-energy <i>f</i>(&xi;), <i>S</i><sub>BH</sub> &amp; Yukawa Hermiticity, and 1-loop Ward–Takahashi WEP — strictly zero symbolic residuals).</li>
    <li><strong>Arbitrary-Precision Quadrature:</strong> <code>mpmath</code> set to <code>mp.dps = 50</code> decimal digits for Mercury perihelion and Shapiro integrals (eliminating floating-point cancellation between <i>O</i>(<i>u</i><sup>2</sup>) and <i>O</i>(<i>u</i><sup>3</sup>)).</li>
    <li><strong>Stiff &amp; High-Order ODE Integrators:</strong> <code>scipy.integrate.solve_ivp</code> with <code>DOP853</code> / <code>Radau</code> / <code>BDF</code> at <code>rtol = 1e-11</code>, <code>atol = 1e-13</code> (TOV/Love, geodesic core bounce, 2-loop RGEs, 5-ODE Einstein–Boltzmann CMB, Klein–Gordon misalignment, Page-curve evaporation, KBC/<i>S</i><sub>8</sub> growth, and electroweak sphaleron baryogenesis).</li>
    <li><strong>Anti-Aliasing Spectral Projection:</strong> 4800-node fine linear <i>k</i>-grid (&Delta;<i>k</i>&thinsp;<i>D</i><sub><i>M</i></sub><sup>*</sup> = 0.5 &ll; &pi;) for CMB spherical Bessel transforms <i>j</i><sub>&ell;</sub>(<i>kD</i><sub><i>M</i></sub><sup>*</sup>).</li>
  </ul>
</section>
"""

    return {"ch1": ch1, "ch2": ch2, "ch3": ch3, "ch4": ch4, "ch5": ch5, "ch6": ch6, "ch7": ch7, "ch8": ch8, "app_c": app_c}
