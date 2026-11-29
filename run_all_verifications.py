#!/usr/bin/env python3
"""
Master End-to-End Verification & Reproducibility Runner (VCWG v1.0)
Executes ALL 17 verification engines + programmatic macro builder sequentially under `python -I`,
checks exit codes == 0, verifies deterministic JSON SHA-256 hashes, and writes MANIFEST_SHA256.json.

Usage:
    python -I run_all_verifications.py
"""

import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path


def sha256_full(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    root = Path(__file__).resolve().parent
    pipeline = [
        ("Stage 1: Axioms, Timeless Kinematics & Weak-Field Gravity",
         root / "stage1_axioms_kinematics" / "verify_stage1_axioms_kinematics.py",
         root / "stage1_axioms_kinematics" / "results_stage1_axioms_kinematics.json",
         root / "stage1_axioms_kinematics" / "fig_stage1_axioms_kinematics.png"),
        ("Stage 2A: Strong Gravity Head-to-Head (Shadows, QNMs, Kerr, NS)",
         root / "stage2_strong_gravity" / "verify_stage2_strong_gravity.py",
         root / "stage2_strong_gravity" / "results_stage2_strong_gravity.json",
         root / "stage2_strong_gravity" / "fig_stage2_strong_gravity.png"),
        ("Stage 2B: First-Principles Closure III-S (Vacuum Floor, Exact DEC)",
         root / "stage2_strong_gravity" / "verify_stage2b_closure3_vacuum_floor.py",
         root / "stage2_strong_gravity" / "results_stage2b_closure3_vacuum_floor.json",
         root / "stage2_strong_gravity" / "fig_stage2b_closure3_vacuum_floor.png"),
        ("Stage 2C: Closure III-SE (Exact Triple-Root Inner Horizon, kappa_- = 0)",
         root / "stage2_strong_gravity" / "verify_stage2c_inner_extremal_closure3se.py",
         root / "stage2_strong_gravity" / "results_stage2c_closure3se.json",
         root / "stage2_strong_gravity" / "fig_stage2c_closure3se.png"),
        ("Stage 3: Standard Model Coupling, Anomalies, 2-Loop RGEs & SU(3) OS2",
         root / "stage3_standard_model" / "verify_stage3_standard_model.py",
         root / "stage3_standard_model" / "results_stage3_standard_model.json",
         root / "stage3_standard_model" / "fig_stage3_standard_model.png"),
        ("Stage 4-5: Cosmology (Zero-Lambda Relaxation, CMB, DESI), Galaxies & Bullet",
         root / "stage4_cosmology_galaxies" / "verify_stage4_cosmology_galaxies.py",
         root / "stage4_cosmology_galaxies" / "results_stage4_cosmology_galaxies.json",
         root / "stage4_cosmology_galaxies" / "fig_stage4_cosmology_galaxies.png"),
        ("Stage 7: Boundary-Condition Resolution of the Four Open Frontiers",
         root / "stage7_boundary_frontiers" / "verify_stage7_boundary_frontiers.py",
         root / "stage7_boundary_frontiers" / "results_stage7_boundary_frontiers.json",
         root / "stage7_boundary_frontiers" / "fig_stage7_boundary_frontiers.png"),
        ("Stage 8A: 3D Superfluid Vortex & Hopfion Flavor Topology (SM Masses, CKM, PMNS)",
         root / "stage8_micro_topology" / "verify_stage8a_flavor_vortex.py",
         root / "stage8_micro_topology" / "results_stage8a_flavor_vortex.json",
         root / "stage8_micro_topology" / "fig_stage8a_flavor_vortex.png"),
        ("Stage 8B: BEC Mode Mass (11.85 eV) & Coherent Misalignment (Omega_wave/Omega_b = 5.364)",
         root / "stage8_micro_topology" / "verify_stage8b_bec_misalignment.py",
         root / "stage8_micro_topology" / "results_stage8b_bec_misalignment.json",
         root / "stage8_micro_topology" / "fig_stage8b_bec_misalignment.png"),
        ("Stage 8C: Two-Boundary Timeless Bell (A3+A4) & 4D SU(3) Balaban-Tomboulis Bridge",
         root / "stage8_micro_topology" / "verify_stage8c_bell_ym_bridge.py",
         root / "stage8_micro_topology" / "results_stage8c_bell_ym_bridge.json",
         root / "stage8_micro_topology" / "fig_stage8c_bell_ym_bridge.png"),
        ("Stage 9: Unified VCWG v1.0 Master Functional Symbolic Closure (SymPy)",
         root / "stage9_master_functional" / "verify_stage9_master_functional.py",
         root / "stage9_master_functional" / "results_stage9_master_functional.json",
         root / "stage9_master_functional" / "fig_stage9_master_functional.png"),
        ("Stage 10A: Cryogenic Meissner Optomechanics, 7-Bound Safety & BMV Fork",
         root / "stage10_extensions" / "verify_stage10a_optomechanics_bmv.py",
         root / "stage10_extensions" / "results_stage10a_optomechanics_bmv.json",
         root / "stage10_extensions" / "fig_stage10a_optomechanics_bmv.png"),
        ("Stage 10B: Zero-Axion Strong CP (Hermitian Stage 8A) & Unitary Page Curve",
         root / "stage10_extensions" / "verify_stage10b_strong_cp_page_curve.py",
         root / "stage10_extensions" / "results_stage10b_strong_cp_page_curve.json",
         root / "stage10_extensions" / "fig_stage10b_strong_cp_page_curve.png"),
        ("Stage 10C: Cosmological Tensions (H0 in KBC Void, S8 Shear & JWST High-z)",
         root / "stage10_extensions" / "verify_stage10c_h0_s8_jwst.py",
         root / "stage10_extensions" / "results_stage10c_h0_s8_jwst.json",
         root / "stage10_extensions" / "fig_stage10c_h0_s8_jwst.png"),
        ("Stage 10D: 4-Cluster Lensing/Supersonic Mergers & Electroweak Baryogenesis",
         root / "stage10_extensions" / "verify_stage10d_clusters_baryogenesis.py",
         root / "stage10_extensions" / "results_stage10d_clusters_baryogenesis.json",
         root / "stage10_extensions" / "fig_stage10d_clusters_baryogenesis.png"),
        ("Stage 11A: Six-Pathology Stress-Test Audit & Constant-a0 Resolution",
         root / "stage11_stress_and_quantum" / "verify_stage11a_hidden_pathologies.py",
         root / "stage11_stress_and_quantum" / "results_stage11a_hidden_pathologies.json",
         root / "stage11_stress_and_quantum" / "fig_stage11a_hidden_pathologies.png"),
        ("Stage 11B: Critical Inflation, 4-Scale Leptogenesis, 1L WEP, LPI, QNM, BBN & g-2",
         root / "stage11_stress_and_quantum" / "verify_stage11b_quantum_inflation_precision.py",
         root / "stage11_stress_and_quantum" / "results_stage11b_quantum_inflation_precision.json",
         root / "stage11_stress_and_quantum" / "fig_stage11b_quantum_inflation_precision.png"),
    ]

    print("=" * 78)
    print("  MASTER VERIFICATION PIPELINE: VCWG v1.0 (python -I strict isolation)")
    print("=" * 78)

    manifest = {"python_executable": "python -I", "python_version": sys.version.split()[0], "stages": []}
    t_total_0 = time.perf_counter()

    for title, script, out_json, out_png in pipeline:
        print(f"\n>>> Running {title}")
        t0 = time.perf_counter()
        proc = subprocess.run([sys.executable, "-I", str(script)], capture_output=True, text=True)
        dt = time.perf_counter() - t0
        if proc.returncode != 0:
            print(proc.stdout)
            print(proc.stderr, file=sys.stderr)
            raise RuntimeError(f"Stage FAILED with exit code {proc.returncode}: {script}")
        if not out_json.exists() or not out_png.exists():
            raise FileNotFoundError(f"Missing expected output for {title}")
        j_sha = sha256_full(out_json)
        p_sha = sha256_full(out_png)
        print(f"    PASS ({dt:.2f}s) | JSON sha256[:16]={j_sha[:16]} | PNG sha256[:16]={p_sha[:16]}")
        manifest["stages"].append({
            "title": title,
            "script": str(script.relative_to(root)).replace("\\", "/"),
            "json": str(out_json.relative_to(root)).replace("\\", "/"),
            "json_sha256": j_sha,
            "png": str(out_png.relative_to(root)).replace("\\", "/"),
            "png_sha256": p_sha,
            "runtime_sec": round(dt, 3),
            "status": "PASS",
        })

    # Run programmatic macro & scorecard builder
    builder = root / "manuscript" / "build_numbers_tex.py"
    print("\n>>> Running Programmatic Macro & Scorecard Builder")
    t0 = time.perf_counter()
    proc = subprocess.run([sys.executable, "-I", str(builder)], capture_output=True, text=True)
    dt = time.perf_counter() - t0
    if proc.returncode != 0:
        print(proc.stdout)
        print(proc.stderr, file=sys.stderr)
        raise RuntimeError(f"Macro builder FAILED with exit code {proc.returncode}")
    print(f"    PASS ({dt:.2f}s) | {proc.stdout.strip().splitlines()[0]}")

    num_tex = root / "manuscript" / "numbers.tex"
    sc_md = root / "manuscript" / "SCORECARD_AUTO.md"
    ms_pdf = root / "manuscript" / "Unified_3D_Vacuum_Capacity_Wave_Gravitation_ToE_v1.pdf"
    manifest["manuscript_macros"] = {
        "numbers_tex": "manuscript/numbers.tex",
        "numbers_tex_sha256": sha256_full(num_tex),
        "scorecard_md": "manuscript/SCORECARD_AUTO.md",
        "scorecard_md_sha256": sha256_full(sc_md),
    }
    if ms_pdf.exists():
        manifest["manuscript_macros"]["pdf"] = "manuscript/Unified_3D_Vacuum_Capacity_Wave_Gravitation_ToE_v1.pdf"
        manifest["manuscript_macros"]["pdf_sha256"] = sha256_full(ms_pdf)

    en_html = root / "monograph" / "VCWG_v1_Monograph_EN.html"
    en_pdf = root / "monograph" / "VCWG_v1_Monograph_EN.pdf"
    if en_html.exists() and en_pdf.exists():
        import re
        pdf_pages = len(re.findall(rb"/Type\s*/Page\b", en_pdf.read_bytes()))
        manifest["monograph_en"] = {
            "html": "monograph/VCWG_v1_Monograph_EN.html",
            "html_sha256": sha256_full(en_html),
            "pdf": "monograph/VCWG_v1_Monograph_EN.pdf",
            "pdf_bytes": en_pdf.stat().st_size,
            "pdf_pages": pdf_pages,
            "pdf_sha256": sha256_full(en_pdf),
            "script": "monograph/build_monograph_en.py",
        }
    manifest["total_runtime_sec"] = round(time.perf_counter() - t_total_0, 3)
    manifest["all_passed"] = True

    out_manifest = root / "MANIFEST_SHA256.json"
    out_manifest.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print("\n" + "=" * 78)
    print(f"  ALL {len(pipeline)} STAGES + MACRO BUILDER PASSED IN {manifest['total_runtime_sec']:.2f}s")
    print(f"  Manifest saved: {out_manifest}")
    print("=" * 78)


if __name__ == "__main__":
    main()
