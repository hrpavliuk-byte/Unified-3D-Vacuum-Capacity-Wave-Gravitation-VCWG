#!/usr/bin/env python3
"""
Orchestrator building the complete full-length English Monograph of VCWG v1.0
(including all Step-by-Step Theorems, Proofs, Explicit ODEs, 3x3 Matrices, and Appendices A–C):
  - monograph/VCWG_v1_Monograph_EN.html
  - monograph/VCWG_v1_Monograph_EN.pdf

Usage:
    python -I monograph/build_monograph_en.py
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from monograph_core import book_css, compile_html_to_pdf, load_all_stage_data, sha16
from en_chapters_1_4 import render_en_front_and_ch1_4
from en_chapters_5_9 import render_en_ch5_9_and_appendices
from en_deep_proofs import build_en_deep_proofs
from en_foundational_derivations import build_en_foundational_derivations
from en_stage10_extensions import build_en_stage10_extensions
from en_stage11_extensions import build_en_stage11_extensions


def build_english_monograph() -> tuple[Path, Path]:
    bundle = load_all_stage_data(ROOT)
    css = book_css("VCWG v1.0 Monograph — Unified 3D Vacuum-Capacity Wave Gravitation", "Page")
    proofs = build_en_deep_proofs(bundle)
    found = build_en_foundational_derivations(bundle)
    s10 = build_en_stage10_extensions(bundle, ROOT)
    s11 = build_en_stage11_extensions(bundle, ROOT)

    body = render_en_front_and_ch1_4(bundle) + render_en_ch5_9_and_appendices(bundle, ROOT)
    # Add Chapter 10 and Appendix C to Table of Contents
    toc_ch9 = '<li class="toc-item"><span class="toc-ch">Chapter 9. Experimental Roadmap (2026–2035), Meissner BMV, Literature &amp; Open Limits</span><span class="toc-sub">Cryo-XHV Lab &middot; Figure 9.1 &middot; Prior Art</span></li>'
    assert toc_ch9 in body, "Missing EN toc_ch9 anchor"
    toc_ch10 = toc_ch9 + '\n    <li class="toc-item"><span class="toc-ch">Chapter 10. Adversarial Referee Defense: Twelve Hard Objections &amp; Rebuttals</span><span class="toc-sub">12 Canonical Critiques &middot; Falsification Matrix</span></li>'
    body = body.replace(toc_ch9, toc_ch10, 1)

    toc_anchor = '<li class="toc-item"><span class="toc-ch">Appendix B. Cryptographic SHA-256 Registry &amp; Scholarly Bibliography</span><span class="toc-sub">Reproducibility &middot; 33 References</span></li>'
    assert toc_anchor in body, "Missing EN toc_anchor"
    toc_extra = toc_anchor + '\n    <li class="toc-item"><span class="toc-ch">Appendix C. Complete Primary Constants, Empirical Datasets &amp; Solver Standards</span><span class="toc-sub">CODATA 2022 &middot; PDG 2024 &middot; Tolerances</span></li>'
    body = body.replace(toc_anchor, toc_extra, 1)

    markers = [
        ("<!-- ==================== CHAPTER 2 ==================== -->", "ch1"),
        ("<!-- ==================== CHAPTER 3 ==================== -->", "ch2"),
        ("<!-- ==================== CHAPTER 4 ==================== -->", "ch3"),
        ("<!-- ==================== CHAPTER 5 ==================== -->", "ch4"),
        ("<!-- ==================== CHAPTER 6 ==================== -->", "ch5"),
        ("<!-- ==================== CHAPTER 7 ==================== -->", "ch6"),
        ("<!-- ==================== CHAPTER 8 ==================== -->", "ch7"),
        ("<!-- ==================== CHAPTER 9 ==================== -->", "ch8"),
    ]
    for marker, pkey in markers:
        idx = body.find(marker)
        if idx == -1:
            raise ValueError(f"Missing chapter marker: {marker}")
        close_idx = body.rfind("</section>", 0, idx)
        extra_s10 = ("\n" + s10[pkey]) if pkey in s10 else ""
        extra_s11 = ("\n" + s11[pkey]) if pkey in s11 else ""
        body = body[:close_idx] + proofs[pkey] + "\n" + found[pkey] + extra_s10 + extra_s11 + "\n" + body[close_idx:]

    # Inject Stage 10A Cryogenic Meissner & BMV section right before Section 9.3
    lit_marker = "<h2>9.3 Scholarly Literature Positioning"
    idx_lit = body.find(lit_marker)
    if idx_lit == -1:
        raise ValueError("Missing EN Section 9.3 marker")
    body = body[:idx_lit] + s10["ch9_lab"] + "\n  " + body[idx_lit:]

    # Inject Stage 10A–10D and Stage 11A–11B rows into Appendix A scorecard table
    app_a_marker = "<!-- ==================== APPENDIX A ==================== -->"
    idx_a = body.find(app_a_marker)
    if idx_a == -1:
        raise ValueError("Missing Appendix A marker")
    tb_a = body.find("</tbody>", idx_a)
    if tb_a == -1:
        raise ValueError("Missing Appendix A tbody close")
    body = body[:tb_a] + s10["app_a_rows"] + "\n" + s11["app_a_rows"] + "\n    " + body[tb_a:]

    # Inject Stage 10A–10D and Stage 11A–11B rows into Appendix B SHA-256 registry table
    app_b_marker = "<!-- ==================== APPENDIX B & REFERENCES ==================== -->"
    idx_b = body.find(app_b_marker)
    if idx_b == -1:
        raise ValueError("Missing Appendix B marker")
    tb_b = body.find("</tbody>", idx_b)
    if tb_b == -1:
        raise ValueError("Missing Appendix B tbody close")
    body = body[:tb_b] + s10["app_b_rows"] + s11["app_b_rows"] + "    " + body[tb_b:]

    # Re-find Appendix A marker (offset shifted) to inject Chapter 10 immediately before it
    idx_a2 = body.find(app_a_marker)
    body = body[:idx_a2] + found["ch10"] + "\n" + body[idx_a2:]

    body = body + proofs["app_c"]

    unexpanded = re.findall(r"\{[A-Za-z_][^}]*\}", body)
    if unexpanded:
        raise RuntimeError(f"Unexpanded Python template placeholders in EN HTML body: {unexpanded}")

    html = (
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<title>Unified 3D Vacuum-Capacity Wave Gravitation and Continuum Framework (VCWG v1.0) — Complete Monograph</title>\n'
        f'<style>{css}</style>\n</head>\n<body>\n{body}\n</body>\n</html>\n'
    )

    out_dir = ROOT / "monograph"
    out_dir.mkdir(parents=True, exist_ok=True)
    html_path = out_dir / "VCWG_v1_Monograph_EN.html"
    pdf_path = out_dir / "VCWG_v1_Monograph_EN.pdf"
    html_path.write_text(html, encoding="utf-8")
    pdf_bytes = compile_html_to_pdf(html_path, pdf_path)
    print(f"Built EN Monograph HTML: {html_path}")
    print(f"Built EN Monograph PDF:  {pdf_path} ({pdf_bytes:,} bytes, sha256[:16]={sha16(pdf_path)})")
    return html_path, pdf_path


if __name__ == "__main__":
    build_english_monograph()
