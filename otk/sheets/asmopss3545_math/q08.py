"""ข้อ 8 — |y| ≤ |x| cuts off half of the disc of radius 2: 2π = 44/7. The key has 77.

``check`` measures the share of directions that satisfy y² ≤ x²."""
from math import cos, pi, sin

PARAMS = {'r2': 4}
ANSWER = 44 / 7
VARIANTS = [{'r2': 9}]


def solve(r2=4):
    return 22 / 7 * r2 / 2


def check(r2=4):
    n = 4000
    turn = [2 * pi * (k + 0.5) / n for k in range(n)]
    return 22 / 7 * r2 * sum(sin(t) ** 2 <= cos(t) ** 2 for t in turn) / n
