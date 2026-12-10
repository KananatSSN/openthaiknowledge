"""ข้อ 40 — 54 hemispheres of radius 1 hold 54·(2/3)π = 36π = (4/3)πR³, so R³ = 27 and R = 3 (option 4).

The answer is R for n hemispheres of radius r. ``check`` bisects on R."""

from fractions import Fraction

PARAMS = {'n': 54, 'r': 1}
ANSWER = 3
VARIANTS = [{'n': 16}, {'n': 128}, {'n': 2, 'r': 2}]
TOL = 1e-9


def solve(n=54, r=1):
    r3 = Fraction(n, 2) * r ** 3
    R = round(float(r3) ** (1 / 3))
    assert R ** 3 == r3
    return R


def check(n=54, r=1):
    import math
    target = n * 2 / 3 * math.pi * r ** 3
    lo, hi = 0.0, 100.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if 4 / 3 * math.pi * m ** 3 < target else (lo, m)
    v = lo
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
