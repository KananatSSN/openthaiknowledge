"""ข้อ 17 — d = 3/2. S₄ₘ − 4Sₘ = 6m²d gives 3600 = 9m², m = 20; then a₁ = 2 and a₄₀ = 2 + 39·3/2 = 121/2.

``gap``, ``one`` and ``four`` are the 3, 325 and 4900. ``check`` tries m."""
from fractions import Fraction
from math import isqrt

PARAMS = {'gap': 3, 'one': 325, 'four': 4900}
ANSWER = Fraction(121, 2)
VARIANTS = [{'gap': 4, 'one': 25, 'four': 400}, {'gap': 2, 'one': 55, 'four': 820}, {'one': 345, 'four': 4980}]


def solve(gap, one, four):
    d = Fraction(gap, 2)
    m = isqrt(int((four - 4 * one) / (6 * d)))
    first = Fraction(one, m) - (m - 1) * d / 2
    return first + (2 * m - 1) * d


def check(gap, one, four):
    out = []
    for m in range(1, 200):
        d = Fraction(gap, 2)
        a = (one - d * m * (m - 1) / 2) / m
        if sum(a + d * k for k in range(4 * m)) == four:
            out.append(a + d * (2 * m - 1))
    return out[0] if len(out) == 1 else None
