"""ข้อ 26 — BC + CA ≤ √2 · AB, so the least value is 1/(1 + √2) = √2 − 1: p² + q² = 5.

``check`` lowers the ratio over the angle by a fine search; k is a factor in front of AB in the numerator."""
from math import cos, pi, sin, sqrt

PARAMS = {'k': 1}
ANSWER = 5
VARIANTS = [{'k': 2}]


def solve(k=1):
    # k(√2 − 1) = √(2k²) − k
    return (2 * k * k) ** 2 + k * k


def check(k=1):
    low = min(k / (1 + sin(t) + cos(t)) for t in (pi / 2 * i / 10000 for i in range(1, 10000)))
    found = [(p, q) for q in range(1, 50) for p in (round((low + q) ** 2),) if abs(sqrt(p) - q - low) < 1e-9]
    assert len(found) == 1
    return found[0][0] ** 2 + found[0][1] ** 2

