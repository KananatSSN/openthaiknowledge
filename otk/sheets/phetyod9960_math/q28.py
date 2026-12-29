"""ข้อ 28 — sin θ − 4k cos θ = 5k − 1 needs 1 + 16k² ≥ (5k − 1)²: 0 ≤ k ≤ 10/9, so A + 9B = 10.

``check`` scans θ."""
from math import cos, pi, sin

PARAMS = {'p': 5}
ANSWER = 10
VARIANTS = [{'p': 6}]
TOL = 1e-4


def solve(p=5):
    return 0 + 9 * 2 * p / (p * p - 16)


def check(p=5):
    values = [(1 + sin(t)) / (p + 4 * cos(t)) for t in (2 * pi * k / 40000 for k in range(40000))]
    return min(values) + 9 * max(values)
