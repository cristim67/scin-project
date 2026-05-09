"""Funcții obiectiv pentru experimente PSO (optimizare neliniară fără restricții)."""
from __future__ import annotations

import numpy as np


def sphere(x: np.ndarray) -> float:
    """f*(0)=0, convexă — baseline ușor."""
    return float(np.sum(x * x))


def rastrigin(x: np.ndarray) -> float:
    """Multimodă clasică; f*(0)=0; A=10."""
    A = 10.0
    n = x.shape[0]
    return float(A * n + np.sum(x * x - A * np.cos(2 * np.pi * x)))


def ackley(x: np.ndarray) -> float:
    """Multimodă; f*(0)=0."""
    a, b, c = 20.0, 0.2, 2 * np.pi
    n = float(x.shape[0])
    s1 = np.sum(x * x)
    s2 = np.sum(np.cos(c * x))
    return float(-a * np.exp(-b * np.sqrt(s1 / n)) - np.exp(s2 / n) + a + np.e)


FUNCS = {"sphere": sphere, "rastrigin": rastrigin, "ackley": ackley}


def bounds_for(name: str) -> tuple[float, float]:
    if name == "rastrigin":
        return -5.12, 5.12
    if name == "ackley":
        return -32.768, 32.768
    return -5.0, 5.0


def random_particles(rng: np.random.Generator, dim: int, lo: float, hi: float, n: int) -> np.ndarray:
    return rng.uniform(lo, hi, size=(n, dim))

