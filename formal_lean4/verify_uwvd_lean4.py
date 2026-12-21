#!/usr/bin/env python3
"""
Standalone Lean 4.36.0 verifier for UWVD v5.0.0 (synchronized with UPD v4.0.0 / AD-090):
  1. formal_lean4/UWVD_Wave_Vortex_Formal_Proofs.lean  (18 universal ordered-field algebraic identities)
  2. formal_lean4/UWVD_Ledger_Checks.lean              (5 zero-axiom arithmetic ledger consistency checks)
Writes LF-only formal_lean4/uwvd_v2_lean4_report.json.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import time
from pathlib import Path

FDIR = Path(__file__).resolve().parent


def find_lean() -> str:
    for cand in [
        os.environ.get("LEAN_EXE", ""),
        os.environ.get("LEAN_BIN", ""),
        str(Path.home() / ".elan" / "bin" / "lean.exe"),
        str(Path.home() / ".elan" / "bin" / "lean"),
        shutil.which("lean") or "",
    ]:
        if cand and Path(cand).exists():
            return cand
    raise FileNotFoundError("lean executable not found in PATH or ~/.elan/bin")


def audit_file(lean_bin: str, lean_file: Path) -> dict:
    t0 = time.perf_counter()
    proc = subprocess.run([lean_bin, str(lean_file)], capture_output=True, text=True, encoding="utf-8")
    dt = time.perf_counter() - t0
    out = proc.stdout + "\n" + proc.stderr
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    bad = []
    audited = 0
    zero_ax = 0
    for ln in out.splitlines():
        if "does not depend on any axioms" in ln:
            audited += 1
            zero_ax += 1
        elif "depends on axioms:" in ln:
            audited += 1
            m = re.search(r"\[([^\]]+)\]", ln)
            if m:
                for ax in (x.strip() for x in m.group(1).split(",") if x.strip()):
                    if ax not in allowed:
                        bad.append(ax)
    sorry_hits = sum(1 for ln in out.splitlines() if "sorryAx" in ln or "declaration uses 'sorry'" in ln)
    warn_hits = sum(1 for ln in out.splitlines() if ": warning:" in ln)
    err_hits = sum(1 for ln in out.splitlines() if ": error" in ln)
    return {
        "file": lean_file.name,
        "exit_code": proc.returncode,
        "elapsed_sec": round(dt, 2),
        "audited_declarations": audited,
        "zero_axiom_declarations": zero_ax,
        "sorry_count": sorry_hits,
        "warning_count": warn_hits,
        "error_count": err_hits,
        "bad_axioms": bad,
        "PASS": bool(proc.returncode == 0 and sorry_hits == 0 and warn_hits == 0 and err_hits == 0 and not bad),
        "tail": out.splitlines()[-15:] if proc.returncode != 0 else [],
    }


def main() -> int:
    lean_bin = find_lean()
    ver = subprocess.run([lean_bin, "--version"], capture_output=True, text=True).stdout.strip()
    r_id = audit_file(lean_bin, FDIR / "UWVD_Wave_Vortex_Formal_Proofs.lean")
    r_lg = audit_file(lean_bin, FDIR / "UWVD_Ledger_Checks.lean")
    rep = {
        "lean_version": ver.split("version ")[-1].split(",")[0] if "version " in ver else ver,
        "algebraic_identities": r_id,
        "ledger_checks": r_lg,
        "uwvd_universal_algebraic_identities": r_id["audited_declarations"],
        "uwvd_zero_axiom_ledger_checks": r_lg["audited_declarations"],
        "inherited_upd_companion_theorems_audit_open": 112,
        "sorry_count": r_id["sorry_count"] + r_lg["sorry_count"],
        "warning_count": r_id["warning_count"] + r_lg["warning_count"],
        "error_count": r_id["error_count"] + r_lg["error_count"],
        "bad_axioms": r_id["bad_axioms"] + r_lg["bad_axioms"],
        "edition": "UWVD v5.0.0 (synchronized with UPD v4.0.0 / AD-090)",
        "ALL_PASSED": bool(r_id["PASS"] and r_lg["PASS"] and r_id["audited_declarations"] == 18 and r_lg["audited_declarations"] == 5),
    }
    (FDIR / "uwvd_v2_lean4_report.json").write_bytes((json.dumps(rep, indent=2) + "\n").encode("utf-8"))
    print(json.dumps(rep, indent=2))
    return 0 if rep["ALL_PASSED"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
