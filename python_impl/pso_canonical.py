#!/usr/bin/env python3
"""PSO clasic (Kenny & Eberhart): viteze și poziții cu coeficienți fixi."""
from __future__ import annotations

import argparse
import sys
import time

import numpy as np

from benchmarks import FUNCS, bounds_for, random_particles


def run_pso(
    func_name: str,
    dim: int,
    n_particles: int,
    max_iter: int,
    seed: int,
    w: float = 0.729,
    c1: float = 1.49445,
    c2: float = 1.49445,
) -> tuple[float, np.ndarray, list[float]]:
    rng = np.random.default_rng(seed)
    f = FUNCS[func_name]
    lo, hi = bounds_for(func_name)

    x = random_particles(rng, dim, lo, hi, n_particles)
    v = rng.uniform(-(hi - lo), hi - lo, size=x.shape)

    fitness = np.array([f(x[i]) for i in range(n_particles)])
    pbest = x.copy()
    pbest_val = fitness.copy()
    g_idx = int(np.argmin(pbest_val))
    gbest = pbest[g_idx].copy()
    gbest_val = float(pbest_val[g_idx])

    history: list[float] = [gbest_val]

    for _ in range(max_iter):
        r1 = rng.random((n_particles, dim))
        r2 = rng.random((n_particles, dim))
        v = w * v + c1 * r1 * (pbest - x) + c2 * r2 * (gbest - x)
        x = x + v
        x = np.clip(x, lo, hi)

        fitness = np.array([f(x[i]) for i in range(n_particles)])
        improved = fitness < pbest_val
        pbest[improved] = x[improved]
        pbest_val[improved] = fitness[improved]
        gi = int(np.argmin(pbest_val))
        if pbest_val[gi] < gbest_val:
            gbest_val = float(pbest_val[gi])
            gbest = pbest[gi].copy()
        history.append(gbest_val)

    return gbest_val, gbest, history


def main() -> None:
    p = argparse.ArgumentParser(description="PSO canonic (Python/NumPy)")
    p.add_argument("--function", choices=list(FUNCS.keys()), default="rastrigin")
    p.add_argument("--dim", type=int, default=10)
    p.add_argument("--swarm", type=int, default=40)
    p.add_argument("--iter", type=int, default=200)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--w", type=float, default=0.729)
    p.add_argument("--c1", type=float, default=1.49445)
    p.add_argument("--c2", type=float, default=1.49445)
    p.add_argument("--append-to", type=str, default="", help="Fișier CSV pentru benchmark")
    args = p.parse_args()

    t0 = time.perf_counter()
    best_f, _, _ = run_pso(
        args.function, args.dim, args.swarm, args.iter, args.seed, args.w, args.c1, args.c2
    )
    elapsed = time.perf_counter() - t0

    line = (
        f"canonical_python,{args.function},{args.dim},{args.swarm},{args.iter},"
        f"{elapsed:.6f},{best_f:.10g},{args.seed}\n"
    )
    if args.append_to:
        with open(args.append_to, "a", encoding="utf-8") as fp:
            fp.write(line)
    else:
        sys.stdout.write(line)


if __name__ == "__main__":
    main()
