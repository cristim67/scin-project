# Implementări GNU Octave — PSO

## Cerință

GNU Octave 6+ (`octave-cli` sau `octave` în `PATH`).

## Fișiere

- `eval_obj.m`, `bounds_for.m` — funcții obiectiv și domenii.
- `pso_canonical.m`, `pso_inertia.m` — doi algoritmi PSO echivalenți cu variantele Python.
- `run_once.m` — intrare CLI pentru benchmark (apelat din `experiments/run_benchmark.py`).

## Test manual

```bash
cd ..
octave-cli --no-gui --quiet octave_impl/run_once.m canonical 10 40 200 42 rastrigin /tmp/out.csv
cat /tmp/out.csv
```
