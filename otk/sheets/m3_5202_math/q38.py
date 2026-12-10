"""ข้อ 38 — (2/3)πr³ = 18π gives r³ = 27, r = 3 (option 2).

The answer is r for volume kπ. ``check`` bisects."""

from fractions import Fraction

PARAMS = {'k': 18}
ANSWER = 3
VARIANTS = [{'k': 144}, {'k': 486}, {'k': 1152}]
TOL = 1e-9


def solve(k=18):
    r3 = Fraction(3 * k, 2)
    r = round(float(r3) ** (1 / 3))
    assert r ** 3 == r3
    return r


def check(k=18):
    lo, hi = 0.0, 100.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if 2 / 3 * m ** 3 < k else (lo, m)
    v = lo
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
