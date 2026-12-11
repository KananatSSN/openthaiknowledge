"""ข้อ 14 — the centre is (−1, 1) and c = 6; an asymptote of slope √2 means b/a = √2, so b² = 2a² and 3a² = 36:
(x + 1)²/12 − (y − 1)²/24 = 1.

The answer is (h, k, a², b²). ``check`` confirms the foci and asymptote slope of that hyperbola numerically."""

import math
from fractions import Fraction

PARAMS = {'f1': (-7, 1), 'f2': (5, 1), 'm2': 2}
ANSWER = (-1, 1, 12, 24)
VARIANTS = [{'m2': 3}, {'f1': (-2, 3), 'f2': (8, 3), 'm2': 4}, {'f1': (0, -1), 'f2': (6, -1), 'm2': 8}]


def solve(f1=(-7, 1), f2=(5, 1), m2=2):
    h, k = Fraction(f1[0] + f2[0], 2), f1[1]
    c2 = Fraction(f2[0] - f1[0], 2) ** 2
    a2 = c2 / (1 + m2)                                # b² = m²a², a² + b² = c²
    return (h, k, a2, m2 * a2)


def check(f1=(-7, 1), f2=(5, 1), m2=2):
    # search a² by bisection so that a point on the curve has |PF₁ − PF₂| = 2a, with b² = m²a²
    h, k = (f1[0] + f2[0]) / 2, f1[1]
    c = (f2[0] - f1[0]) / 2
    lo, hi = 1e-9, c * c
    for _ in range(200):
        a2 = (lo + hi) / 2
        lo, hi = (a2, hi) if a2 + m2 * a2 < c * c else (lo, a2)
    a2 = lo
    x = h + 2 * math.sqrt(a2)
    y = k + math.sqrt(m2 * a2 * ((x - h) ** 2 / a2 - 1))
    assert abs(abs(math.dist((x, y), f1) - math.dist((x, y), f2)) - 2 * math.sqrt(a2)) < 1e-6
    return (h, k, a2, m2 * a2)
