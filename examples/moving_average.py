#!/usr/bin/env python3
"""Offline synthetic one-step forecast comparison; Python standard library only."""
from __future__ import annotations

import math
import random

SEED = 20261229
N = 240
WINDOW = 7
LEVEL = 10.0
NOISE_BY_REGIME = ((0, 120, 0.5), (120, N, 2.0))


def generate() -> tuple[list[float], list[float]]:
    rng = random.Random(SEED)
    values: list[float] = []
    sigmas: list[float] = []
    for i in range(N):
        sigma = 0.5 if i < 120 else 2.0
        values.append(LEVEL + rng.gauss(0.0, sigma))
        sigmas.append(sigma)
    return values, sigmas


def score(actual: list[float], predicted: list[float]) -> tuple[float, float]:
    errors = [p - y for y, p in zip(actual, predicted)]
    mae = sum(abs(e) for e in errors) / len(errors)
    rmse = math.sqrt(sum(e * e for e in errors) / len(errors))
    return mae, rmse


def main() -> None:
    values, sigmas = generate()
    print(f"seed={SEED} n={N} window={WINDOW} eval=80:120,200:240")
    print("regime\tmodel\tn\tMAE\tRMSE")
    # Keep each evaluation block entirely within its noise regime. The low block
    # is deliberately before the transition; the high block follows a long run-in.
    for start, end, label in ((80, 120, "low_sigma_0.5"), (200, N, "high_sigma_2.0")):
        # Index i is forecast from observations strictly before i.
        actual = values[start:end]
        naive = [values[i - 1] for i in range(start, end)]
        moving = [sum(values[i - WINDOW:i]) / WINDOW for i in range(start, end)]
        for model, predictions in (("naive_last", naive), ("moving_average_7", moving)):
            mae, rmse = score(actual, predictions)
            print(f"{label}\t{model}\t{len(actual)}\t{mae:.6f}\t{rmse:.6f}")


if __name__ == "__main__":
    main()
