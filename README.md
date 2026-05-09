# Modeling and simulation of PSO in Python and GNU Octave

Course project for **modeling and simulation** (workflow similar to the TAPSM project): nature-inspired meta-heuristic (**Particle Swarm Optimization**), alternative implementations, custom experiments, and a short article in scientific format.

## Layout

| Directory | Purpose |
| :--- | :--- |
| `python_impl/` | Canonical PSO and PSO with variable inertia (NumPy) |
| `octave_impl/` | The same variants in GNU Octave |
| `experiments/` | Benchmark orchestration, plots, optional sweep over swarm size |
| `report/` | LaTeX source `paper.tex` (abstract, introduction, algorithm, platform, results, conclusions, bibliography) |
| `img/` | Figures generated automatically after experiments |

## Setup

```bash
pip install -r requirements.txt
```

You need **Python 3** with **NumPy** and **matplotlib** (for plots). For the Octave implementations: **GNU Octave 6+** (`octave-cli` or `octave` on your `PATH`).

## Main experiments

Produces `benchmark_results.csv` and figures under `img/`:

```bash
PYTHON=/path/to/python3_with_numpy python3 experiments/run_benchmark.py
```

(`PYTHON=` is optional; by default the same interpreter as `python3` is used.) Use a Python that has NumPy and matplotlib installed (e.g. conda/anaconda if the system Python lacks those packages).

## Appendix — varying swarm size

```bash
python3 experiments/sweep_swarm.py
```

Produces `annex_swarm_sweep.csv` (quality / time trade-off for Rastrigin at \(D=60\)).

## Assignment deliverables

1. **PDF report**: built from `report/paper.tex`.
2. **Code archive**: this repository (include result CSVs if you want fixed numbers at submission).

## Author

Cristi Miloiu 