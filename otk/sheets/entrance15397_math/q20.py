"""ข้อ 20 — 2⁻¹ > 3⁻¹, so 3 fails for negative x.

``check`` tests numbers."""
from math import exp, log, sqrt

PARAMS = {'low': -4}                            # x starts here in statement 3
ANSWER = '3'
VARIANTS = [{'low': 0}]


def solve(low=-4):
    return '3' if low < 0 else 'ไม่มี'


def check(low=-4):
    A = (0.3, 0.8, 2, 5)
    t = (abs(sqrt((5 + 2 * sqrt(6)) / (5 - 2 * sqrt(6))) - 5 - 2 * sqrt(6)) < 1e-9,
         all(abs(a ** x - exp(x * log(a))) < 1e-9 * a ** x for a in A for x in (-3, -0.5, 0, 2.5)),
         all(a ** x <= b ** x for a in A for b in A for x in range(low, 5) if a < b),
         all(abs(log(x) / log(a) - n * log(x) / log(a ** n)) < 1e-9 for a in A for n in range(1, 6) for x in (0.1, 1, 7)))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v) or 'ไม่มี'
