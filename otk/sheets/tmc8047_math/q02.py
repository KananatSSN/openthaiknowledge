"""ข้อ 2 — The numerator is 2√42 + 4√42 and the denominator √42 + 3√42, so x = 3/2, rational but not whole.

``check`` compares the squares; roots are the four numbers under the roots."""
from fractions import Fraction
from math import isqrt, sqrt

PARAMS = {'roots': (168, 672, 42, 378)}
ANSWER = Fraction(3, 2)
VARIANTS = [{'roots': (18, 50, 8, 32)}]


def solve(roots=(168, 672, 42, 378)):
    base = min(roots)
    assert all(isqrt(r * base) ** 2 == r * base for r in roots)
    a, b, c, d = (Fraction(isqrt(r * base), base) for r in roots)
    return (a + b) / (c + d)


def check(roots=(168, 672, 42, 378)):
    a, b, c, d = map(sqrt, roots)
    x = Fraction((a + b) / (c + d)).limit_denominator(100)
    return x if abs(float(x) - (a + b) / (c + d)) < 1e-12 else None

