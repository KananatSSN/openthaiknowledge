"""ข้อ 26 — |z| = 1 and z² = ±i, so |z + 1/z|² = |z² + 1|² = 2.

The question is |z + ``k``/z|² with k = 1. ``check`` uses all four roots."""
import cmath
import math

PARAMS = {'k': 1}
ANSWER = 2
VARIANTS = [{'k': 2}, {'k': 0}, {'k': -3}]


def solve(k):
    return k * k + 1


def check(k):
    values = [abs(z + k / z) ** 2 for z in (cmath.exp(1j * math.pi * (2 * n + 1) / 4) for n in range(4))]
    return values[0] if max(values) - min(values) < 1e-9 else None
