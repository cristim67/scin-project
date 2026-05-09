#!/usr/bin/env python3
"""
Orchestrează experimentele: patru implementări × funcții × dimensiuni × dimensiune roi.
Generează benchmark_results.csv și apelează plot_results.py.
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
OUT = ROOT / "benchmark_results.csv"
OCTAVE = shutil.which("octave-cli") or shutil.which("octave")

FUNCTIONS = ["rastrigin", "ackley"]
# Dimensiuni mari ale problemei (optimizare în spații de căutare high-dimensional).
DIMS = [30, 60, 100]
SWARMS = [20, 40, 80]
ITERS = 200
SEEDS = [1, 2, 3]


def run(cmd: list[str]) -> None:
    r = subprocess.run(cmd, cwd=str(ROOT))
    if r.returncode != 0:
        raise RuntimeError(f"Comanda a eșuat ({r.returncode}): {' '.join(cmd)}")


def main() -> None:
    if OUT.exists():
        OUT.unlink()

    with open(OUT, "w", encoding="utf-8") as f:
        f.write("implementation,function,dim,swarm,iter,time_seconds,best_fitness,seed\n")

    py_can = ROOT / "python_impl" / "pso_canonical.py"
    py_in = ROOT / "python_impl" / "pso_inertia.py"
    oc_script = ROOT / "octave_impl" / "run_once.m"

    if not OCTAVE:
        print("Avertisment: octave-cli/octave nu este în PATH — sar implementările Octave.", file=sys.stderr)

    total = len(FUNCTIONS) * len(DIMS) * len(SWARMS) * len(SEEDS) * (4 if OCTAVE else 2)
    done = 0

    for func in FUNCTIONS:
        for dim in DIMS:
            for swarm in SWARMS:
                for seed in SEEDS:
                    run(
                        [
                            PY,
                            str(py_can),
                            "--function",
                            func,
                            "--dim",
                            str(dim),
                            "--swarm",
                            str(swarm),
                            "--iter",
                            str(ITERS),
                            "--seed",
                            str(seed),
                            "--append-to",
                            str(OUT),
                        ]
                    )
                    done += 1
                    print(f"[{done}/{total}] canonical_python {func} D={dim} N={swarm} seed={seed}")

                    run(
                        [
                            PY,
                            str(py_in),
                            "--function",
                            func,
                            "--dim",
                            str(dim),
                            "--swarm",
                            str(swarm),
                            "--iter",
                            str(ITERS),
                            "--seed",
                            str(seed),
                            "--append-to",
                            str(OUT),
                        ]
                    )
                    done += 1
                    print(f"[{done}/{total}] inertia_python {func} D={dim} N={swarm} seed={seed}")

                    if OCTAVE:
                        subprocess.run(
                            [
                                OCTAVE,
                                "--no-gui",
                                "--quiet",
                                str(oc_script),
                                "canonical",
                                str(dim),
                                str(swarm),
                                str(ITERS),
                                str(seed),
                                func,
                                str(OUT),
                            ],
                            cwd=str(ROOT),
                            check=True,
                            stderr=subprocess.DEVNULL,
                        )
                        done += 1
                        print(f"[{done}/{total}] canonical_octave {func} D={dim} N={swarm} seed={seed}")

                        subprocess.run(
                            [
                                OCTAVE,
                                "--no-gui",
                                "--quiet",
                                str(oc_script),
                                "inertia",
                                str(dim),
                                str(swarm),
                                str(ITERS),
                                str(seed),
                                func,
                                str(OUT),
                            ],
                            cwd=str(ROOT),
                            check=True,
                            stderr=subprocess.DEVNULL,
                        )
                        done += 1
                        print(f"[{done}/{total}] inertia_octave {func} D={dim} N={swarm} seed={seed}")

    plot_script = ROOT / "experiments" / "plot_results.py"
    if plot_script.exists():
        subprocess.run([PY, str(plot_script), str(OUT)], cwd=str(ROOT), check=False)

    print(f"\nRezultate în: {OUT}")
    summarize(OUT)


def summarize(csv_path: Path) -> None:
    """Referință în consolă: Rastrigin la dimensiune medie D=60, roi N=80."""
    rows = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        for row in r:
            if row["function"] == "rastrigin" and int(row["dim"]) == 60 and int(row["swarm"]) == 80:
                rows.append(row)
    if not rows:
        return
    from collections import defaultdict

    acc = defaultdict(list)
    for row in rows:
        acc[row["implementation"]].append(float(row["time_seconds"]))
    print("\n--- Timp mediu (s) pentru Rastrigin D=60, roi=80 ---")
    for impl in sorted(acc):
        t = sum(acc[impl]) / len(acc[impl])
        print(f"  {impl}: {t:.6f}")


if __name__ == "__main__":
    main()
