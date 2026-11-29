#!/usr/bin/env python3
"""
Shared Data Loader, Book Typography CSS, Math Markup Helpers, and Cross-Platform Headless PDF Compiler
for the VCWG v1.0 Monograph (zero hardcoded numerical results; reads all 17 verified JSONs).
"""

import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path


def sha16(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def sha64(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_all_stage_data(root: Path) -> dict:
    """Load all 17 deterministic JSON outputs and portable relative figure paths."""
    paths = {
        "s1": root / "stage1_axioms_kinematics/results_stage1_axioms_kinematics.json",
        "s2a": root / "stage2_strong_gravity/results_stage2_strong_gravity.json",
        "s2b": root / "stage2_strong_gravity/results_stage2b_closure3_vacuum_floor.json",
        "s2c": root / "stage2_strong_gravity/results_stage2c_closure3se.json",
        "s3": root / "stage3_standard_model/results_stage3_standard_model.json",
        "s4": root / "stage4_cosmology_galaxies/results_stage4_cosmology_galaxies.json",
        "s7": root / "stage7_boundary_frontiers/results_stage7_boundary_frontiers.json",
        "s8a": root / "stage8_micro_topology/results_stage8a_flavor_vortex.json",
        "s8b": root / "stage8_micro_topology/results_stage8b_bec_misalignment.json",
        "s8c": root / "stage8_micro_topology/results_stage8c_bell_ym_bridge.json",
        "s9": root / "stage9_master_functional/results_stage9_master_functional.json",
        "s10a": root / "stage10_extensions/results_stage10a_optomechanics_bmv.json",
        "s10b": root / "stage10_extensions/results_stage10b_strong_cp_page_curve.json",
        "s10c": root / "stage10_extensions/results_stage10c_h0_s8_jwst.json",
        "s10d": root / "stage10_extensions/results_stage10d_clusters_baryogenesis.json",
        "s11a": root / "stage11_stress_and_quantum/results_stage11a_hidden_pathologies.json",
        "s11b": root / "stage11_stress_and_quantum/results_stage11b_quantum_inflation_precision.json",
    }
    fig_rels = {
        "f1": "stage1_axioms_kinematics/fig_stage1_axioms_kinematics.png",
        "f2a": "stage2_strong_gravity/fig_stage2_strong_gravity.png",
        "f2b": "stage2_strong_gravity/fig_stage2b_closure3_vacuum_floor.png",
        "f2c": "stage2_strong_gravity/fig_stage2c_closure3se.png",
        "f3": "stage3_standard_model/fig_stage3_standard_model.png",
        "f4": "stage4_cosmology_galaxies/fig_stage4_cosmology_galaxies.png",
        "f7": "stage7_boundary_frontiers/fig_stage7_boundary_frontiers.png",
        "f8a": "stage8_micro_topology/fig_stage8a_flavor_vortex.png",
        "f8b": "stage8_micro_topology/fig_stage8b_bec_misalignment.png",
        "f8c": "stage8_micro_topology/fig_stage8c_bell_ym_bridge.png",
        "f9": "stage9_master_functional/fig_stage9_master_functional.png",
        "f10a": "stage10_extensions/fig_stage10a_optomechanics_bmv.png",
        "f10b": "stage10_extensions/fig_stage10b_strong_cp_page_curve.png",
        "f10c": "stage10_extensions/fig_stage10c_h0_s8_jwst.png",
        "f10d": "stage10_extensions/fig_stage10d_clusters_baryogenesis.png",
        "f11a": "stage11_stress_and_quantum/fig_stage11a_hidden_pathologies.png",
        "f11b": "stage11_stress_and_quantum/fig_stage11b_quantum_inflation_precision.png",
    }
    figs = {}
    for fk, rel in fig_rels.items():
        if not (root / rel).exists():
            raise FileNotFoundError(f"Missing verified figure: {root / rel}")
        figs[fk] = f"../{rel}"
    data = {}
    shas = {}
    shas_full = {}
    for k, p in paths.items():
        if not p.exists():
            raise FileNotFoundError(f"Missing verified JSON: {p}")
        data[k] = json.loads(p.read_text(encoding="utf-8"))
        shas[k] = sha16(p)
        shas_full[k] = sha64(p)
    return {"d": data, "sha": shas, "sha_full": shas_full, "fig": figs, "paths": paths}


def frac(num: str, den: str) -> str:
    return f'<span class="frac"><span class="num">{num}</span><span class="den">{den}</span></span>'


def sqrt_box(expr: str) -> str:
    return f'<span class="sqrt-wrap"><span class="sqrt-sym">&radic;</span><span class="sqrt-body">{expr}</span></span>'


def big_br(ch: str) -> str:
    return f'<span class="big-br">{ch}</span>'


def op_lim(sym: str, top: str, bot: str) -> str:
    return (
        f'<span class="op-wrap">'
        f'<span class="op-top">{top}</span>'
        f'<span class="op-sym">{sym}</span>'
        f'<span class="op-bot">{bot}</span>'
        f'</span>'
    )


def ubrace(expr: str, label: str) -> str:
    return (
        f'<span class="ub-wrap">'
        f'<span class="ub-expr">{expr}</span>'
        f'<span class="ub-bar"></span>'
        f'<span class="ub-lbl">{label}</span>'
        f'</span>'
    )


def eq_block(expr: str, eq_num: str) -> str:
    return (
        f'<div class="eq-row">'
        f'<div class="eq-main">{expr}</div>'
        f'<div class="eq-num">({eq_num})</div>'
        f'</div>'
    )


def book_css(running_header: str, page_word: str) -> str:
    return f"""
  @page {{
    size: A4;
    margin: 24mm 22mm 24mm 22mm;
    @top-left {{
      content: "{running_header}";
      font-family: "Segoe UI", Arial, sans-serif;
      font-size: 7.8pt;
      color: #607285;
      letter-spacing: 0.3px;
      border-bottom: 0.5pt solid #d0dae4;
      padding-bottom: 3pt;
      margin-bottom: 6pt;
    }}
    @top-right {{
      content: "H. Pavliuk (2026)";
      font-family: "Segoe UI", Arial, sans-serif;
      font-size: 7.8pt;
      color: #607285;
      border-bottom: 0.5pt solid #d0dae4;
      padding-bottom: 3pt;
      margin-bottom: 6pt;
    }}
    @bottom-center {{
      content: "{page_word} " counter(page) " / " counter(pages);
      font-family: "Segoe UI", Arial, sans-serif;
      font-size: 8.5pt;
      color: #4f6275;
    }}
  }}
  @page :first {{
    margin: 20mm 20mm 20mm 20mm;
    @top-left {{ content: none; border: none; }}
    @top-right {{ content: none; border: none; }}
    @bottom-center {{ content: none; }}
  }}

  * {{ box-sizing: border-box; }}
  body {{
    font-family: "Georgia", "Cambria", "Times New Roman", serif;
    font-size: 11pt;
    line-height: 1.58;
    color: #1a222b;
    max-width: 900px;
    margin: 0 auto;
    padding: 0;
  }}

  /* Title Page */
  .title-page {{
    min-height: 252mm;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 16mm 8mm 8mm 8mm;
    border-top: 6px solid #0d253f;
    border-bottom: 4px solid #1b4f72;
    background: linear-gradient(180deg, #f7fafd 0%, #ffffff 35%, #ffffff 100%);
    page-break-after: always;
  }}
  .tp-kicker {{
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 9pt;
    font-weight: 700;
    letter-spacing: 2.2px;
    text-transform: uppercase;
    color: #1b4f72;
    margin-bottom: 14px;
  }}
  .tp-title {{
    font-size: 23pt;
    line-height: 1.22;
    font-weight: 700;
    color: #0d253f;
    margin: 0 0 14px 0;
  }}
  .tp-subtitle {{
    font-size: 12.5pt;
    line-height: 1.42;
    color: #344e67;
    font-style: italic;
    margin: 0 0 26px 0;
    padding-bottom: 18px;
    border-bottom: 1.8px solid #c9d8e6;
  }}
  .tp-author-block {{
    margin: 18px 0 24px 0;
  }}
  .tp-author {{
    font-size: 14pt;
    font-weight: 700;
    color: #102a43;
    margin-bottom: 4px;
  }}
  .tp-affil {{
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 9.5pt;
    color: #486581;
  }}
  .tp-master-preview {{
    background: #f0f5fa;
    border: 1.2px solid #b8cde0;
    border-left: 4.5px solid #0d253f;
    border-radius: 4px;
    padding: 14px 16px;
    margin: 22px 0;
  }}
  .tp-master-label {{
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 8pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1.2px;
    color: #1b4f72;
    margin-bottom: 8px;
  }}
  .tp-meta-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px 18px;
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 8.6pt;
    color: #334e68;
    border-top: 1px solid #d9e2ec;
    padding-top: 14px;
  }}
  .tp-meta-grid strong {{ color: #0d253f; }}
  .tp-local-banner {{
    background: #fff8e1;
    border: 1px solid #e6b800;
    border-left: 4px solid #b26a00;
    padding: 8px 12px;
    margin-top: 14px;
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 8.4pt;
    color: #5d3a00;
  }}

  /* Chapter & Section Headings */
  .chapter-start {{ page-break-before: always; }}
  .ch-header {{
    border-bottom: 2px solid #0d253f;
    margin-bottom: 14px;
    padding-bottom: 6px;
    page-break-after: avoid;
  }}
  .ch-num {{
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 8.5pt;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #1b4f72;
    margin-bottom: 3px;
  }}
  .ch-title {{
    font-size: 16.5pt;
    font-weight: 700;
    color: #0d253f;
    line-height: 1.25;
    margin: 0;
  }}
  h2 {{
    font-size: 12.2pt;
    color: #102a43;
    margin: 16px 0 6px 0;
    border-bottom: 0.8px solid #d4dfe8;
    padding-bottom: 2px;
    page-break-after: avoid;
  }}
  h3 {{
    font-size: 10.6pt;
    color: #1b4f72;
    margin: 12px 0 4px 0;
    page-break-after: avoid;
  }}
  p {{ margin: 0 0 8px 0; text-align: justify; hyphens: auto; }}
  ul, ol {{ margin: 4px 0 10px 0; padding-left: 20px; }}
  li {{ margin-bottom: 4px; text-align: justify; }}

  /* Table of Contents */
  .toc-list {{ list-style: none; padding-left: 0; margin: 10px 0; }}
  .toc-item {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
    gap: 18px;
    border-bottom: 1px dotted #bcccdc;
    padding: 5px 2px;
    font-size: 9.6pt;
    text-align: left;
  }}
  .toc-ch {{ font-weight: 700; color: #0d253f; flex: 1; text-align: left; }}
  .toc-sub {{ color: #486581; font-size: 8.4pt; font-family: "Segoe UI", Arial, sans-serif; white-space: nowrap; text-align: right; flex-shrink: 0; }}

  /* Callout Boxes */
  .box {{
    background: #f8fbfe;
    border: 1px solid #cddbe8;
    border-left: 3.5px solid #1b4f72;
    border-radius: 3px;
    padding: 9px 13px;
    margin: 10px 0;
    page-break-inside: avoid;
  }}
  .flow-box {{
    background: #f8fbfe;
    border: 1px solid #cddbe8;
    border-left: 3.5px solid #1b4f72;
    border-radius: 3px;
    padding: 10px 14px;
    margin: 10px 0;
    page-break-inside: auto;
  }}
  .flow-box li {{ page-break-inside: avoid; margin-bottom: 6px; }}
  .note-box {{
    background: #f4f9f6;
    border: 1px solid #c3decb;
    border-left: 3.5px solid #2e7d32;
    border-radius: 3px;
    padding: 9px 13px;
    margin: 10px 0;
    page-break-inside: avoid;
  }}
  .note-box .box-title {{ color: #1b5e20; }}
  .theorem-box {{
    background: #f5f7fb;
    border: 1.2px solid #b5c6dc;
    border-left: 4px solid #163a63;
    border-radius: 3px;
    padding: 11px 15px;
    margin: 13px 0;
    page-break-inside: avoid;
  }}
  .theorem-box .box-title {{ color: #163a63; }}
  .proof-box {{
    background: #fcfdff;
    border-left: 2.2px solid #8aa4bf;
    padding: 6px 14px;
    margin: 8px 0 14px 4px;
    font-size: 10.3pt;
  }}
  .qed {{ float: right; font-weight: 700; color: #163a63; }}
  table.mat-tbl {{
    width: auto;
    margin: 8px auto;
    border: none;
    border-left: 2px solid #1a222b;
    border-right: 2px solid #1a222b;
    border-radius: 5px;
    font-family: "Cambria Math", "Georgia", serif;
    font-size: 9.8pt;
  }}
  table.mat-tbl td {{ border: none; background: transparent !important; padding: 3px 9px; text-align: center; }}
  .master-box {{
    background: #f0f5fb;
    border: 1.4px solid #9dbbd6;
    border-left: 4.5px solid #0d253f;
    border-radius: 4px;
    padding: 12px 15px;
    margin: 12px 0;
    page-break-inside: avoid;
  }}
  .nogo-box {{
    background: #fff7f7;
    border: 1px solid #f2c6c6;
    border-left: 4px solid #b71c1c;
    border-radius: 3px;
    padding: 9px 13px;
    margin: 10px 0;
    page-break-inside: avoid;
  }}
  .open-box {{
    background: #fffcf2;
    border: 1px solid #ead8a4;
    border-left: 4px solid #b26a00;
    border-radius: 3px;
    padding: 9px 13px;
    margin: 10px 0;
    page-break-inside: avoid;
  }}
  .box-title {{
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 8.6pt;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    margin-bottom: 5px;
    color: #0d253f;
  }}
  .nogo-box .box-title {{ color: #9c1a1a; }}
  .open-box .box-title {{ color: #8c5200; }}

  /* Equations */
  .eq-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin: 10px 0;
    padding: 4px 6px;
    page-break-inside: avoid;
  }}
  .eq-main {{
    flex: 1;
    text-align: center;
    font-family: "Cambria Math", "Georgia", serif;
    font-size: 10.6pt;
    line-height: 1.35;
    color: #0e1a26;
  }}
  .eq-num {{
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 8.8pt;
    color: #52677c;
    margin-left: 10px;
    white-space: nowrap;
  }}
  .frac {{
    display: inline-flex;
    flex-direction: column;
    align-items: center;
    vertical-align: middle;
    margin: 0 2px;
    font-size: 0.92em;
    line-height: 1.15;
  }}
  .frac .num {{ border-bottom: 1px solid #1a222b; padding: 0 3px 1px 3px; }}
  .frac .den {{ padding: 1px 3px 0 3px; }}
  .big-br {{ font-size: 1.55em; font-weight: 300; vertical-align: middle; padding: 0 2px; color: #102a43; }}
  .sqrt-wrap {{ display: inline-flex; align-items: stretch; vertical-align: middle; margin: 0 2px; }}
  .sqrt-sym {{ font-size: 1.45em; line-height: 1.0; display: flex; align-items: center; padding-right: 1px; }}
  .sqrt-body {{ display: inline-block; border-top: 1px solid #1a222b; padding: 2px 3px 0 3px; }}
  .op-wrap {{
    display: inline-flex;
    flex-direction: column;
    align-items: center;
    vertical-align: middle;
    margin: 0 3px;
    line-height: 1.0;
  }}
  .op-sym {{ font-size: 1.65em; line-height: 0.95; }}
  .op-top, .op-bot {{ font-size: 0.68em; color: #243b53; }}
  .ub-wrap {{
    display: inline-flex;
    flex-direction: column;
    align-items: center;
    vertical-align: top;
    margin: 0 3px;
  }}
  .ub-bar {{
    width: 96%;
    height: 4px;
    border-bottom: 1.2px solid #1b4f72;
    border-left: 1.2px solid #1b4f72;
    border-right: 1.2px solid #1b4f72;
    border-radius: 0 0 3px 3px;
    margin-top: 2px;
  }}
  .ub-lbl {{
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 6.7pt;
    color: #1b4f72;
    margin-top: 2px;
    white-space: nowrap;
  }}

  /* Tables */
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 10px 0 13px 0;
    font-size: 8.5pt;
    font-family: "Segoe UI", Arial, sans-serif;
    page-break-inside: avoid;
  }}
  table.long-table {{ page-break-inside: auto; }}
  table.long-table tr {{ page-break-inside: avoid; page-break-after: auto; }}
  th, td {{
    border: 1px solid #c5d4e2;
    padding: 4.5px 6px;
    text-align: left;
    vertical-align: top;
  }}
  th {{
    background: #102a43;
    color: #ffffff;
    font-weight: 600;
    font-size: 8.2pt;
  }}
  tr:nth-child(even) td {{ background: #f7fafd; }}

  /* Figures */
  figure {{
    margin: 12px 0 14px 0;
    padding: 6px;
    border: 1px solid #d4dfe8;
    border-radius: 3px;
    background: #ffffff;
    text-align: center;
    page-break-inside: avoid;
  }}
  figure img {{
    max-width: 100%;
    max-height: 152mm;
    width: auto;
    height: auto;
    display: block;
    margin: 0 auto;
  }}
  figcaption {{
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 8.2pt;
    color: #3b4f63;
    margin-top: 6px;
    text-align: left;
    line-height: 1.38;
  }}

  /* Tags & Code */
  .tag {{
    display: inline-block;
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 7.2pt;
    font-weight: 700;
    padding: 1px 5px;
    border-radius: 3px;
    white-space: nowrap;
  }}
  .t-ax {{ background: #e3f2fd; color: #0d47a1; }}
  .t-der {{ background: #e8f5e9; color: #1b5e20; }}
  .t-mod {{ background: #fff3e0; color: #b25e00; }}
  .t-nogo {{ background: #ffebee; color: #b71c1c; }}
  .t-open {{ background: #f3e5f5; color: #6a1b9a; }}
  code {{
    font-family: "Consolas", "Courier New", monospace;
    font-size: 8.6pt;
    background: #eef3f8;
    padding: 0.5px 3.5px;
    border-radius: 2.5px;
    color: #102a43;
  }}
  pre {{
    font-family: "Consolas", "Courier New", monospace;
    font-size: 8.1pt;
    background: #f4f7fa;
    border: 1px solid #d4dfe8;
    border-radius: 3px;
    padding: 8px 10px;
    overflow-x: auto;
    line-height: 1.4;
    page-break-inside: avoid;
  }}
  .bib-list {{
    font-size: 8.6pt;
    line-height: 1.42;
    padding-left: 22px;
  }}
  .bib-list li {{ margin-bottom: 4px; }}
"""


def _find_headless_browser() -> Path:
    """Locate a Chromium-based browser cross-platform (PATH or standard install roots)."""
    for exe in ("msedge", "microsoft-edge", "google-chrome", "chromium", "chromium-browser", "chrome"):
        found = shutil.which(exe)
        if found:
            return Path(found)
    pf86 = os.environ.get("ProgramFiles(x86)", "")
    pf64 = os.environ.get("ProgramFiles", "")
    candidates = [
        Path(pf86) / "Microsoft/Edge/Application/msedge.exe" if pf86 else None,
        Path(pf64) / "Microsoft/Edge/Application/msedge.exe" if pf64 else None,
        Path(pf64) / "Google/Chrome/Application/chrome.exe" if pf64 else None,
        Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"),
        Path("/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"),
    ]
    for cand in candidates:
        if cand is not None and cand.exists():
            return cand
    raise FileNotFoundError("No Chromium/Edge executable found for headless PDF compilation.")


def compile_html_to_pdf(html_path: Path, pdf_path: Path) -> int:
    """Compile HTML to PDF via headless Chromium/Edge with an isolated temporary user profile."""
    browser = _find_headless_browser()
    with tempfile.TemporaryDirectory(prefix="vcwg_mono_pdf_") as tmp_profile:
        cmd = [
            str(browser),
            "--headless=new",
            "--disable-gpu",
            "--disable-extensions",
            "--no-first-run",
            f"--user-data-dir={tmp_profile}",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            html_path.as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        if res.returncode != 0 or not pdf_path.exists() or pdf_path.stat().st_size < 10000:
            raise RuntimeError(
                f"Headless PDF print failed (rc={res.returncode}): {res.stderr[:400]}"
            )
    return pdf_path.stat().st_size
