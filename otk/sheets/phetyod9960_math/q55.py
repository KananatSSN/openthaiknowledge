"""ข้อ 55 — f(B) = 2 sin B + 1 > 1; f(B) − 2 < m < f(B) + 2 for every angle B needs m ≤ 3.

``check`` scans the angles of a triangle."""
from math import cos, pi, sin

PARAMS = {'w': 2}
ANSWER = 3
VARIANTS = [{'w': 3}]
TOL = 1e-3


def solve(w=2):
    return 1 + w


def check(w=2):
    values = [4 * sin(b) * sin(pi / 4 + b / 2) ** 2 + cos(2 * b) for b in (pi * k / 20000 for k in range(1, 20000))]
    low, high = max(values) - w, min(values) + w
    assert low < high
    return high
