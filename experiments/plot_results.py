#!/usr/bin/env python3
"""Generează figuri din CSV-ul de benchmark."""
from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
IMG = ROOT / "img"


def main() -> None:
    csv_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "benchmark_results.csv"
    if not csv_path.exists():
        print(f"Lipsește {csv_path}", file=sys.stderr)
        sys.exit(1)

    rows = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        rows.extend(csv.DictReader(f))

    # Medie timp pe (implementation, function, dim) — agregă swarm și seed
    agg = defaultdict(list)
    for row in rows:
        key = (row["implementation"], row["function"], int(row["dim"]))
        agg[key].append(float(row["time_seconds"]))

    mean_time = {k: sum(v) / len(v) for k, v in agg.items()}

    IMG.mkdir(parents=True, exist_ok=True)

    # Figura 1: timp vs dimensiune pentru Rastrigin, toate implementările
    impls = sorted({r["implementation"] for r in rows})
    dims = sorted({int(r["dim"]) for r in rows})
    func_target = "rastrigin"

    plt.figure(figsize=(8, 5))
    for impl in impls:
        ys = []
        xs = []
        for d in dims:
            key = (impl, func_target, d)
            if key in mean_time:
                xs.append(d)
                ys.append(mean_time[key])
        if xs:
            plt.plot(xs, ys, marker="o", label=impl)
    plt.xlabel("Dimensiune problemă (D)")
    plt.ylabel("Timp mediu (s)")
    plt.title(f"Timp de execuție vs. dimensiune — {func_target}")
    plt.grid(True, alpha=0.3)
    plt.legend(fontsize=8)
    plt.tight_layout()
    p1 = IMG / "time_vs_dim_rastrigin.png"
    plt.savefig(p1, dpi=150)
    plt.close()
    print(f"Scrie {p1}")

    # Figura 2: calitate soluție (fitness mediu) vs dim pentru Rastrigin
    agg_f = defaultdict(list)
    for row in rows:
        if row["function"] != func_target:
            continue
        key = (row["implementation"], int(row["dim"]))
        agg_f[key].append(float(row["best_fitness"]))
    mean_fit = {k: sum(v) / len(v) for k, v in agg_f.items()}

    plt.figure(figsize=(8, 5))
    for impl in impls:
        ys = []
        xs = []
        for d in dims:
            key = (impl, d)
            if key in mean_fit:
                xs.append(d)
                ys.append(mean_fit[key])
        if xs:
            plt.semilogy(xs, ys, marker="o", label=impl)
    plt.xlabel("Dimensiune problemă (D)")
    plt.ylabel("Fitness mediu (scală log)")
    plt.title(f"Calitatea soluției (mai mic = mai bun) — {func_target}")
    plt.grid(True, alpha=0.3)
    plt.legend(fontsize=8)
    plt.tight_layout()
    p2 = IMG / "fitness_vs_dim_rastrigin.png"
    plt.savefig(p2, dpi=150)
    plt.close()
    print(f"Scrie {p2}")


if __name__ == "__main__":
    main()
