#!/usr/bin/env python3
"""
Variază dimensiunea roiului (N) pentru Rastrigin la D mare — compromis calitate / timp.
Ieșire: annex_swarm_sweep.csv
"""
from __future__ import annotations

import csv
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PY = os.environ.get("PYTHON", sys.executable)
OUT = ROOT / "annex_swarm_sweep.csv"
OCTAVE = shutil.which("octave-cli") or shutil.which("octave")

SWARMS = list(range(20, 121, 20))
DIM = 60
ITERS = 200
SEED = 42


def parse_pso_line(line: str) -> dict:
    """Parsează rândul CSV emis de scripturile Python / Octave."""
    parts = line.strip().split(",")
    impl, func, dim, swarm, iters, t, fit, seed = parts[:8]
    return {
        "implementation": impl,
        "function": func,
        "dim": dim,
        "swarm": swarm,
        "iter": iters,
        "time_seconds": t,
        "best_fitness": fit,
        "seed": seed,
    }


def run_py(script: Path, swarm: int) -> dict:
    r = subprocess.run(
        [
            PY,
            str(script),
            "--function",
            "rastrigin",
            "--dim",
            str(DIM),
            "--swarm",
            str(swarm),
            "--iter",
            str(ITERS),
            "--seed",
            str(SEED),
        ],
        cwd=str(ROOT),
        check=True,
        capture_output=True,
        text=True,
    )
    return parse_pso_line(r.stdout)


def run_octave(variant: str, swarm: int) -> dict:
    oc_script = ROOT / "octave_impl" / "run_once.m"
    tmp = ROOT / "_oct.csv"
    if tmp.exists():
        tmp.unlink()
    subprocess.run(
        [
            OCTAVE or "",
            "--no-gui",
            "--quiet",
            str(oc_script),
            variant,
            str(DIM),
            str(swarm),
            str(ITERS),
            str(SEED),
            "rastrigin",
            str(tmp),
        ],
        cwd=str(ROOT),
        check=True,
        stderr=subprocess.DEVNULL,
    )
    line = open(tmp, encoding="utf-8").read().strip()
    tmp.unlink()
    return parse_pso_line(line)


def main() -> None:
    py_can = ROOT / "python_impl" / "pso_canonical.py"
    py_in = ROOT / "python_impl" / "pso_inertia.py"

    if not OCTAVE:
        print("Avertisment: fără Octave în PATH — sweep doar pentru variantele Python.", file=sys.stderr)

    rows_out = []
    for swarm in SWARMS:
        for script in (py_can, py_in):
            row = run_py(script, swarm)
            rows_out.append(row)

        if OCTAVE:
            rows_out.append(run_octave("canonical", swarm))
            rows_out.append(run_octave("inertia", swarm))

    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(
            f,
            fieldnames=["implementation", "dim", "swarm", "iter", "time_seconds", "best_fitness", "seed"],
        )
        w.writeheader()
        for row in rows_out:
            w.writerow(
                {
                    "implementation": row["implementation"],
                    "dim": row["dim"],
                    "swarm": row["swarm"],
                    "iter": row["iter"],
                    "time_seconds": row["time_seconds"],
                    "best_fitness": row["best_fitness"],
                    "seed": row["seed"],
                }
            )

    best = min(rows_out, key=lambda x: float(x["best_fitness"]))
    print(f"Scrie {OUT}")
    print(f"Min fitness în sweep: {best['implementation']} N={best['swarm']} → f={best['best_fitness']}")


if __name__ == "__main__":
    main()
