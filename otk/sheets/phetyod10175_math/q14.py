"""ข้อ 14 — a₄ = 14 and (14 − 2d)(14 + 2d) = 52 give d = 6, a₁ = −4: S₁₀ = 5(−8 + 54) = 230.

``check`` searches integer progressions."""
from math import sqrt

PARAMS = {'product': 52}
ANSWER = 230
VARIANTS = [{'product': 96}]


def solve(product=52):
    d = sqrt(14 * 14 - product) / 2
    return 5 * (2 * (14 - 3 * d) + 9 * d)


def check(product=52):
    hits = [sum(a + k * d for k in range(10)) for a in range(-100, 101) for d in range(1, 50)
            if 2 * a + 6 * d == 28 and (a + d) * (a + 5 * d) == product]
    assert len(hits) == 1
    return hits[0]
