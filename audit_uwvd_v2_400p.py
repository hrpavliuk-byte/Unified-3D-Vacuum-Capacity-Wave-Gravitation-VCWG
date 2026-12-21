#!/usr/bin/env python3
"""
Master Zero-Trust Audit & LF-Only SHA-256 Manifest Generator for UWVD v2.1
==========================================================================
Audits:
  1. Standalone 10-experiment + real-data results (`data/results_uwvd_v2_master.json`,
     `standalone_zero_external_paths == True`, `ALL_PASSED == True`).
  2. Lean 4.36.0 verification report (`formal_lean4/uwvd_v2_lean4_report.json`:
     18 universal ordered-field algebraic identities + 4 zero-axiom ledger checks,
     plus 120 inherited companion UPD theorems explicitly marked audit-open).
  3. LaTeX build logs (EN & RU): 0 undef refs/cites, 0 multiply defined, 0 missing chars,
     0 Overfull > 15pt.
  4. Rendered PDFs (EN & RU): 0 literal '??' strings, 0 internal workflow/audit IDs, non-empty pages.
  5. International & publication cleanliness: 0 Cyrillic in EN, 0 personal Windows paths,
     0 retired DOIs, 0 banned hype terms (`miracle`, `triumph`, `monumental`),
     0 external sibling paths, and 0 internal review/decision tags across sources and PDFs.
  6. Generates LF-only (`\n`, zero `\r`) `MANIFEST_SHA256.txt` for all international files
     (strictly excluding `*_LOCAL_RU.*`, `chapters_ru/`, `uwvd_preamble_ru.tex`, `frontmatter_ru.tex`).
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent
LATEX_DIR = ROOT / "latex"
RETIRED_DOIS = (("2422" + "6129"), "25107529")
CYRILLIC_RE = re.compile(r"[\u0400-\u04FF]")
WINPATH_RE = re.compile(r"[A-Za-z]:\\Users\\|C:/Users/")
HYPE_RE = re.compile(r"\b(miracle|miraculous|triumph|triumphs|monumental)\b", re.I)
INTERNAL_TAG_RE = re.compile(
    r"(?:\bAD-\d{2,3}\b|\bD-(?:023|4[0-9]{2})\b|\bRev\s+\d{2,3}\b|\bWIP\b|"
    r"\[(?:ANSATZ|HYPOTHESIS|POSTULATE|DERIVED|OPEN|BENCHMARK|MODEL|\u0410\u041d\u0417\u0410\u0426|\u0413\u0418\u041f\u041e\u0422\u0415\u0417\u0410|\u041f\u041e\u0421\u0422\u0423\u041b\u0410\u0422|\u0412\u042b\u0412\u0415\u0414\u0415\u041d\u041e|\u041e\u0422\u041a\u0420\u042b\u0422\u041e)\]|"
    r"AUTHOR_DECISIONS|TO_CLAUDE|TO_ANTIGRAVITY|Collab_Claude|"
    r"Canon Ruling|Author Ruling|Local Master|STRICTLY LOCAL ONLY|"
    r"\.gemini|branch4_open_problems|papers_28)",
    re.I,
)


def audit_tex_log(log_path: Path) -> dict:
    txt = log_path.read_text(encoding="utf-8", errors="ignore")
    undef_ref = len(re.findall(r"Reference .* undefined|There were undefined references", txt))
    undef_cit = len(re.findall(r"Citation .* undefined", txt))
    mult_def = len(re.findall(r"multiply defined|There were multiply-defined labels", txt))
    miss_ch = len(re.findall(r"Missing character:", txt))
    overfulls = [float(m.group(1)) for m in re.finditer(r"Overfull \\hbox \((\d+\.\d+)pt too wide\)", txt)]
    overfull_gt15 = [v for v in overfulls if v > 15.0]
    return {
        "log": log_path.name,
        "UNDEF_REF": undef_ref,
        "UNDEF_CIT": undef_cit,
        "MULT_DEF": mult_def,
        "MISS_CH": miss_ch,
        "OVERFULL_GT_15PT": len(overfull_gt15),
        "max_overfull_pt": round(max(overfulls), 2) if overfulls else 0.0,
        "PASS": bool(undef_ref == 0 and undef_cit == 0 and mult_def == 0 and miss_ch == 0 and len(overfull_gt15) == 0),
    }


def audit_pdf(pdf_path: Path) -> dict:
    doc = pymupdf.open(pdf_path)
    n_pages = len(doc)
    qq_pages = []
    internal_pages = []
    for i, page in enumerate(doc):
        txt = page.get_text()
        if "??" in txt:
            qq_pages.append(i + 1)
        if INTERNAL_TAG_RE.search(txt):
            internal_pages.append(i + 1)
    size_mb = round(pdf_path.stat().st_size / (1024 * 1024), 2)
    return {
        "pdf": pdf_path.name,
        "pages": n_pages,
        "size_mb": size_mb,
        "PDF_QQ_PAGES": qq_pages,
        "PDF_INTERNAL_TAG_PAGES": internal_pages,
        "PASS": bool(n_pages >= 400 and len(qq_pages) == 0 and len(internal_pages) == 0),
    }


def audit_international_cleanliness() -> dict:
    en_files = [
        ROOT / "README.md",
        ROOT / "CITATION.cff",
        ROOT / "verify_uwvd_v2_10exp_master.py",
        ROOT / "voronoi_dec_engine.py",
        ROOT / "formal_lean4" / "UWVD_Wave_Vortex_Formal_Proofs.lean",
        ROOT / "formal_lean4" / "UWVD_Ledger_Checks.lean",
        LATEX_DIR / "UWVD_Wave_Vortex_Treatise_v2_EN.tex",
        LATEX_DIR / "uwvd_preamble_en.tex",
        LATEX_DIR / "frontmatter_en.tex",
        LATEX_DIR / "master_bib_en.tex",
        *sorted((LATEX_DIR / "chapters_en").glob("*.tex")),
    ]
    all_pub_files = [
        *en_files,
        ROOT / "formal_lean4" / "verify_uwvd_lean4.py",
        ROOT / "data" / "results_uwvd_v2_master.json",
        LATEX_DIR / "frontmatter_ru.tex",
        *sorted((LATEX_DIR / "chapters_ru").glob("*.tex")),
        *sorted((LATEX_DIR / "macros").glob("*.tex")),
    ]
    cyr_hits, path_hits, doi_hits, hype_hits, ext_hits, internal_hits = [], [], [], [], [], []
    for f in en_files:
        if not f.exists():
            continue
        t = f.read_text(encoding="utf-8", errors="ignore")
        rel = str(f.relative_to(ROOT))
        if CYRILLIC_RE.search(t):
            cyr_hits.append(rel)
        if WINPATH_RE.search(t):
            path_hits.append(rel)
        for rd in RETIRED_DOIS:
            if rd in t:
                doi_hits.append(f"{rel}:{rd}")
        if f.suffix == ".tex" and HYPE_RE.search(t):
            hype_hits.append(rel)
        if f.suffix == ".py" and "VCWG_v3_0_UPD_Unified" in t:
            ext_hits.append(rel)
    for f in all_pub_files:
        if not f.exists():
            continue
        t = f.read_text(encoding="utf-8", errors="ignore")
        rel = str(f.relative_to(ROOT))
        if INTERNAL_TAG_RE.search(t):
            internal_hits.append(rel)
    return {
        "cyrillic_hits_in_EN": cyr_hits,
        "windows_user_paths_in_EN": path_hits,
        "retired_doi_hits": doi_hits,
        "hype_hits_in_EN_tex": hype_hits,
        "external_sibling_path_hits": ext_hits,
        "internal_tag_hits": internal_hits,
        "PASS": bool(not cyr_hits and not path_hits and not doi_hits and not hype_hits and not ext_hits and not internal_hits),
    }


def write_manifest_lf() -> int:
    entries = []
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(ROOT).as_posix()
        if any(
            seg in rel
            for seg in (
                "__pycache__",
                ".log",
                ".aux",
                ".out",
                ".toc",
                ".lof",
                ".lot",
                "MANIFEST_SHA256.txt",
                "presentation_ru/",
                "presentation_fr/",
                "presentation_nl/",
                "_preview/",
                "_assets/",
            )
        ):
            continue
        if p.suffix == ".html":
            continue
        if "_LOCAL_RU" in rel or "chapters_ru/" in rel or rel.endswith("_ru.tex"):
            continue
        if rel.startswith("latex/") and p.suffix == ".pdf":
            continue
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        entries.append(f"{h}  {rel}")
    # Strictly LF-only ('\n') so `sha256sum -c` succeeds cleanly on Linux/macOS/Windows.
    (ROOT / "MANIFEST_SHA256.txt").write_bytes(("\n".join(entries) + "\n").encode("utf-8"))
    return len(entries)


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "both"
    en_src = LATEX_DIR / "UWVD_Wave_Vortex_Treatise_v2_EN.pdf"
    ru_src = LATEX_DIR / "UWVD_Wave_Vortex_Treatise_v2_LOCAL_RU.pdf"
    en_dst = ROOT / "UWVD_Wave_Vortex_Treatise_v2_EN.pdf"
    ru_dst = ROOT / "UWVD_Wave_Vortex_Treatise_v2_LOCAL_RU.pdf"
    en_audit_target = en_dst
    ru_audit_target = ru_dst
    if en_src.exists():
        try:
            shutil.copy2(en_src, en_dst)
        except PermissionError:
            en_audit_target = en_src
    if ru_src.exists():
        try:
            shutil.copy2(ru_src, ru_dst)
        except PermissionError:
            ru_audit_target = ru_src

    log_en = audit_tex_log(LATEX_DIR / "UWVD_Wave_Vortex_Treatise_v2_EN.log")
    pdf_en = audit_pdf(en_audit_target)
    clean = audit_international_cleanliness()
    lean_uwvd = json.loads((ROOT / "formal_lean4" / "uwvd_v2_lean4_report.json").read_text(encoding="utf-8"))
    lean_upd = json.loads((ROOT / "Formal_Lean4_Verification" / "lean4_verification_report.json").read_text(encoding="utf-8"))
    master_calc = json.loads((ROOT / "data" / "results_uwvd_v2_master.json").read_text(encoding="utf-8"))

    summary = {
        "edition": "UWVD v5.0.0 (Synchronized with UPD v4.0.0)",
        "master_calc_standalone_ALL_PASSED": bool(master_calc["ALL_PASSED"] and master_calc.get("standalone_zero_external_paths")),
        "lean4_uwvd_18id_4checks_ALL_PASSED": lean_uwvd["ALL_PASSED"],
        "lean4_uwvd_algebraic_identities": lean_uwvd["uwvd_universal_algebraic_identities"],
        "lean4_uwvd_ledger_checks": lean_uwvd["uwvd_zero_axiom_ledger_checks"],
        "lean4_inherited_upd_companion_audit_open": lean_upd["total_audited_theorems"],
        "log_EN": log_en,
        "pdf_EN": pdf_en,
        "international_cleanliness": clean,
    }
    ok = bool(
        summary["master_calc_standalone_ALL_PASSED"]
        and summary["lean4_uwvd_18id_4checks_ALL_PASSED"]
        and log_en["PASS"]
        and pdf_en["PASS"]
        and clean["PASS"]
    )
    if mode == "both":
        log_ru = audit_tex_log(LATEX_DIR / "UWVD_Wave_Vortex_Treatise_v2_LOCAL_RU.log")
        pdf_ru = audit_pdf(ru_audit_target)
        summary["log_RU"] = log_ru
        summary["pdf_RU"] = pdf_ru
        summary["ru_root_locked_by_viewer"] = (ru_audit_target != ru_dst)
        ok = ok and log_ru["PASS"] and pdf_ru["PASS"]
        summary["manifest_entries_LF_only"] = write_manifest_lf()
    summary["ALL_PASSED"] = ok
    print(json.dumps(summary, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
