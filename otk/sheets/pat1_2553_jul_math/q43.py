"""ข้อ 43 — 55 − x̄ = 0.5·0.2x̄, so x̄ = 50.

``mark``, ``z`` and ``cv`` are the 55, 0.5 and 20%. ``check`` uses bisection."""
from fractions import Fraction

PARAMS = {'mark': 55, 'z': Fraction(1, 2), 'cv': 20}
ANSWER = 50
VARIANTS = [{'z': -1, 'mark': 40}, {'cv': 10, 'mark': 63}, {'z': 2, 'mark': 70}]


def solve(mark, z, cv):
    return mark / (1 + z * Fraction(cv, 100))


def check(mark, z, cv):
    lo, hi = 1.0, 1000.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (mark - m) / (m * cv / 100) > z else (lo, m)
    return lo
