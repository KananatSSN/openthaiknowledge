"""ข้อ 7 — The two half discs make one disc of radius 7: 22/7 · 49 = 154.

``check`` adds thin strips; a is the side."""
from math import pi, sqrt

PARAMS = {'a': 14}
ANSWER = 154
TOL = 1e-09
VARIANTS = [{'a': 28}]


def solve(a=14):
    return 22 * a * a // 28


def check(a=14):
    n = 4000
    half = sum(sqrt(1 - ((i + 0.5) / n) ** 2) / n for i in range(n)) * 2 * (a / 2) ** 2
    return round(2 * half * (22 / 7) / pi, 2)

