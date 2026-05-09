# GNU Octave implementations — PSO

## Requirement

GNU Octave 6+ (`octave-cli` or `octave` on your `PATH`).

## Files

- `eval_obj.m`, `bounds_for.m` — objective functions and domains.
- `pso_canonical.m`, `pso_inertia.m` — two PSO algorithms equivalent to the Python variants.
- `run_once.m` — CLI entry point for the benchmark (called from `experiments/run_benchmark.py`).

## Manual test

```bash
cd ..
octave-cli --no-gui --quiet octave_impl/run_once.m canonical 10 40 200 42 rastrigin /tmp/out.csv
cat /tmp/out.csv
```
