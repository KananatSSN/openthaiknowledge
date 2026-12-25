"""ข้อ 15 — 7θ = ±(π/2 − 2θ) + 2nπ gives θ = (4n + 1)π/18 or (4n − 1)π/10; the greatest up to 2π is 19π/10: 1910.

``p`` and ``q`` are the 7 and 2. ``check`` comes down from 2π to the first root."""
import math
from fractions import Fraction

PARAMS = {'p': 7, 'q': 2}
ANSWER = 1910
VARIANTS = [{'p': 5}, {'p': 3, 'q': 1}, {'p': 4, 'q': 1}]


def solve(p, q):
    roots = [Fraction(4 * n + 1, 2 * (p + q)) for n in range(40)] + [Fraction(4 * n - 1, 2 * (p - q)) for n in range(1, 40)]
    top = max(r for r in roots if r <= 2)
    return 100 * top.numerator + top.denominator


def check(p, q):
    g = lambda t: math.cos(p * math.pi * t) - math.sin(q * math.pi * t)
    b = 2.0
    a = b - 0.000137                                      # an odd step keeps the roots off the ends
    while g(a) * g(b) > 0:
        a, b = a - 0.000137, a
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
    top = Fraction(a).limit_denominator(100)
    assert abs(top - a) < 1e-9
    return 100 * top.numerator + top.denominator
