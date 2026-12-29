"""ข้อ 35 — the two stand at z = 1.58 and −0.97, so 2.55 s = 51.

``check`` finds the two z values on a normal curve."""
from math import erf, sqrt

PARAMS = {'gap': 51}
ANSWER = 20
TOL = 2e-3
VARIANTS = [{'gap': 25.5}, {'gap': 38.25}]


def solve(gap=51):
    return gap / (1.58 + 0.97)


def check(gap=51):
    def z(below):
        lo, hi = -5.0, 5.0
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if (1 + erf(m / sqrt(2))) / 2 < below else (lo, m)
        return lo
    return gap / (z(1 - 0.057) - z(0.166))
