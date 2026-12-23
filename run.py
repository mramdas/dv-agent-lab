#!/usr/bin/env python3
"""One command for the FIFO labs.

  python run.py doctor
  python run.py smoke
  python run.py test fill
  python run.py regress
  python run.py cover
"""

from __future__ import annotations

import argparse
import os
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / "build"
LOGS = ROOT / "logs"
REPORTS = ROOT / "reports"
DB = ROOT / "regress.db"

VARIANTS = {
    "clean": [],
    "full_late": ["+define+BUG_FULL_LATE"],
    "tb_stale": ["+define+BUG_TB_STALE"],
    "tb_gap": ["+define+BUG_TB_GAP"],
}

TESTS = ("smoke", "fill", "stale", "gap", "cover", "cover_close")


def to_wsl(path: Path) -> str:
    path = path.resolve()
    drive = path.drive.rstrip(":").lower()
    rest = path.as_posix().split(":", 1)[-1]
    return f"/mnt/{drive}{rest}"


def verilator_cmd() -> list[str] | None:
    if shutil.which("verilator"):
        return ["verilator"]
    if os.name == "nt" and shutil.which("wsl"):
        probe = subprocess.run(
            ["wsl", "-d", "Ubuntu", "--", "bash", "-lc", "command -v verilator"],
            capture_output=True,
            text=True,
        )
        if probe.returncode == 0 and probe.stdout.strip():
            return ["wsl", "-d", "Ubuntu", "--", "verilator"]
    return None


def sim_path(path: Path, via_wsl: bool) -> str:
    return to_wsl(path) if via_wsl else str(path)


def compile_tb(variant: str) -> Path:
    cmd = verilator_cmd()
    if cmd is None:
        raise SystemExit("Verilator was not found. Run: python run.py doctor")
    via_wsl = cmd[0] == "wsl"
    out_dir = BUILD / variant
    out_dir.mkdir(parents=True, exist_ok=True)
    exe_name = "Vtb_fifo"
    args = [
        *cmd,
        "--binary",
        "--timing",
        "-Wno-fatal",
        "--top-module",
        "tb_fifo",
        "-Mdir",
        sim_path(out_dir, via_wsl),
        "-o",
        exe_name,
        *VARIANTS[variant],
        sim_path(ROOT / "rtl" / "sync_fifo.sv", via_wsl),
        sim_path(ROOT / "tb" / "tb_fifo.sv", via_wsl),
    ]
    result = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
    if result.returncode != 0:
        sys.stderr.write(result.stdout + result.stderr)
        raise SystemExit(f"compile failed for variant {variant}")
    exe = out_dir / exe_name
    if os.name == "nt" and not via_wsl and (out_dir / (exe_name + ".exe")).exists():
        exe = out_dir / (exe_name + ".exe")
    return exe


def run_sim(variant: str, test: str, seed: int, log_path: Path, cover: Path | None = None) -> int:
    exe = compile_tb(variant)
    cmd = verilator_cmd()
    via_wsl = cmd is not None and cmd[0] == "wsl"
    sim = [sim_path(exe, via_wsl), f"+TEST={test}", f"+SEED={seed}"]
    if cover is not None:
        cover.parent.mkdir(parents=True, exist_ok=True)
        sim.append(f"+COVER={sim_path(cover, via_wsl)}")
    if via_wsl:
        sim = ["wsl", "-d", "Ubuntu", "--", *sim]
    log_path.parent.mkdir(parents=True, exist_ok=True)
    result = subprocess.run(sim, cwd=ROOT, capture_output=True, text=True)
    text = result.stdout + result.stderr
    log_path.write_text(text, encoding="utf-8")
    print(text, end="" if text.endswith("\n") else "\n")
    if "TEST FAIL" in text or result.returncode != 0:
        return 1
    return 0


def run_apb(variant: str) -> int:
    cmd = verilator_cmd()
    if cmd is None:
        raise SystemExit("Verilator was not found. Run: python run.py doctor")
    via_wsl = cmd[0] == "wsl"
    out_dir = BUILD / f"apb_{variant}"
    out_dir.mkdir(parents=True, exist_ok=True)
    defines = ["+define+BUG_APB_SLVERR"] if variant == "slverr" else []
    args = [
        *cmd,
        "--binary",
        "--timing",
        "-Wno-fatal",
        "--top-module",
        "tb_apb",
        "-Mdir",
        sim_path(out_dir, via_wsl),
        "-o",
        "Vtb_apb",
        *defines,
        sim_path(ROOT / "end-project" / "rtl" / "apb_slave.sv", via_wsl),
        sim_path(ROOT / "end-project" / "tb" / "tb_apb.sv", via_wsl),
    ]
    result = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
    if result.returncode != 0:
        sys.stderr.write(result.stdout + result.stderr)
        raise SystemExit("APB compile failed")
    exe = out_dir / "Vtb_apb"
    if os.name == "nt" and not via_wsl and (out_dir / "Vtb_apb.exe").exists():
        exe = out_dir / "Vtb_apb.exe"
    sim = [sim_path(exe, via_wsl)]
    if via_wsl:
        sim = ["wsl", "-d", "Ubuntu", "--", *sim]
    result = subprocess.run(sim, cwd=ROOT, capture_output=True, text=True)
    text = result.stdout + result.stderr
    log_path = LOGS / f"apb_{variant}.log"
    log_path.write_text(text, encoding="utf-8")
    print(text, end="" if text.endswith("\n") else "\n")
    return 1 if "TEST FAIL" in text or result.returncode != 0 else 0


def lint_sva(path: Path) -> int:
    cmd = verilator_cmd()
    if cmd is None:
        raise SystemExit("Verilator was not found. Run: python run.py doctor")
    via_wsl = cmd[0] == "wsl"
    args = [
        *cmd,
        "--lint-only",
        "--assert",
        "-Wno-fatal",
        "--top-module",
        "fifo_sva",
        sim_path(path, via_wsl),
    ]
    result = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
    text = result.stdout + result.stderr
    if text:
        print(text, end="" if text.endswith("\n") else "\n")
    print("sva lint: PASS" if result.returncode == 0 else "sva lint: FAIL")
    return result.returncode


def doctor() -> int:
    ok = True
    print(f"python: {sys.version.split()[0]}")
    cmd = verilator_cmd()
    if cmd is None:
        print("verilator: MISSING")
        ok = False
    else:
        ver = subprocess.run([*cmd, "--version"], capture_output=True, text=True)
        print(f"verilator: {(ver.stdout or ver.stderr).strip()}")
    for tool in ("git",):
        print(f"{tool}: {'found' if shutil.which(tool) else 'MISSING'}")
    for rel in ("rtl/sync_fifo.sv", "tb/tb_fifo.sv", "docs/fifo.md"):
        present = (ROOT / rel).exists()
        print(f"{rel}: {'found' if present else 'MISSING'}")
        ok = ok and present
    print("doctor: PASS" if ok else "doctor: FAIL")
    return 0 if ok else 1


def write_db(rows: list[tuple[str, str, int, str]]) -> None:
    if DB.exists():
        DB.unlink()
    con = sqlite3.connect(DB)
    con.execute(
        "CREATE TABLE results (run TEXT, test TEXT, seed INTEGER, status TEXT, log TEXT)"
    )
    con.executemany("INSERT INTO results VALUES (?, ?, ?, ?, ?)", rows)
    con.commit()
    con.close()


def regress() -> int:
    cases = [
        ("smoke", "clean", "smoke", 1),
        ("fill_clean", "clean", "fill", 11),
        ("fill_full_late", "full_late", "fill", 21),
        ("stale_scoreboard", "tb_stale", "stale", 31),
        ("gap_simultaneous", "tb_gap", "gap", 41),
    ]
    rows = []
    failed = 0
    for name, variant, test, seed in cases:
        log_path = LOGS / f"{name}.log"
        status = run_sim(variant, test, seed, log_path)
        failed += status
        rows.append(("nightly", name, seed, "FAIL" if status else "PASS", f"logs/{name}.log"))
    # Environment failure: do not simulate.
    infra = LOGS / "license_checkout.log"
    infra.write_text(
        "UVM_INFO tb_fifo.sv(1) @ 0: start test=smoke seed=51\n"
        "UVM_ERROR tb_fifo.sv(1) @ 0: license checkout failed: verilator license unavailable\n"
        "UVM_ERROR tb_fifo.sv(1) @ 0: TEST FAIL test=smoke seed=51 errors=1\n",
        encoding="utf-8",
    )
    rows.append(("nightly", "license_checkout", 51, "FAIL", "logs/license_checkout.log"))
    write_db(rows)
    print(f"regression written to {DB.name}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="FIFO lab runner")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("doctor")
    sub.add_parser("smoke")
    sub.add_parser("regress")
    sub.add_parser("cover")
    apb = sub.add_parser("apb")
    apb.add_argument("--variant", choices=("clean", "slverr"), default="clean")
    sva = sub.add_parser("sva")
    sva.add_argument("path", nargs="?", default="solutions/lab5/fifo_sva.sv")
    test = sub.add_parser("test")
    test.add_argument("name", choices=TESTS)
    test.add_argument("--variant", choices=sorted(VARIANTS), default="clean")
    test.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    if args.cmd == "doctor":
        return doctor()
    if args.cmd == "smoke":
        return run_sim("clean", "smoke", 1, LOGS / "smoke.log")
    if args.cmd == "regress":
        return regress()
    if args.cmd == "sva":
        return lint_sva((ROOT / args.path).resolve())
    if args.cmd == "apb":
        return run_apb(args.variant)
    if args.cmd == "cover":
        return run_sim("clean", "cover", 1, LOGS / "cover.log", REPORTS / "coverage.txt")
    log_path = LOGS / f"{args.name}_{args.variant}.log"
    cover = REPORTS / "coverage.txt" if args.name in ("cover", "cover_close") else None
    return run_sim(args.variant, args.name, args.seed, log_path, cover)


if __name__ == "__main__":
    raise SystemExit(main())
