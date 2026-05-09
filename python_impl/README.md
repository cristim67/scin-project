# Implementări Python — PSO

## Cerințe

```bash
pip install -r ../requirements.txt
```

## Rulare manuală

```bash
python3 pso_canonical.py --function rastrigin --dim 10 --swarm 40 --iter 200 --seed 1
python3 pso_inertia.py --function ackley --dim 15 --swarm 60 --iter 300 --seed 1
```

Ieșirea este un rând CSV (fără antet) pentru integrare în `experiments/run_benchmark.py`.

## Fișiere

- `benchmarks.py` — funcții obiectiv (Sphere, Rastrigin, Ackley) și domenii de căutare.
- `pso_canonical.py` — PSO cu parametri fixi (inerție și coeficienți cognitiv/social stabiliți în literatură).
- `pso_inertia.py` — aceeași dinamică, cu inerție liniar descrescătoare în timpul iterațiilor.
