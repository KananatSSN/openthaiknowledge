"""ข้อ 10 — 2πr² = 8π gives r = 2; 16π/3 − π/3 = 5π. The answer is the factor of π.

``check`` adds thin layers; s is the 8."""
from math import sqrt

PARAMS = {'s': 8}
ANSWER = 5
TOL = 1e-05
VARIANTS = [{'s': 18}]


def solve(s=8):
    r = sqrt(s / 2)
    return 2 * r ** 3 / 3 - 1 / 3


def check(s=8):
    n, r = 4000, sqrt(s / 2)
    bowl = sum((r * r - ((i + 0.5) * r / n) ** 2) * r / n for i in range(n))
    return bowl - sum(((i + 0.5) / n) ** 2 / n for i in range(n))

