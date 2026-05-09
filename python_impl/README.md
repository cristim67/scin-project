# Python implementations — PSO

## Requirements

```bash
pip install -r ../requirements.txt
```

## Manual runs

```bash
python3 pso_canonical.py --function rastrigin --dim 10 --swarm 40 --iter 200 --seed 1
python3 pso_inertia.py --function ackley --dim 15 --swarm 60 --iter 300 --seed 1
```

Output is one CSV row (no header) for integration with `experiments/run_benchmark.py`.

## Files

- `benchmarks.py` — objective functions (Sphere, Rastrigin, Ackley) and search domains.
- `pso_canonical.py` — PSO with fixed parameters (inertia and cognitive/social coefficients from the literature).
- `pso_inertia.py` — same dynamics, with linearly decreasing inertia over iterations.
