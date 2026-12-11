"""ข้อ 15 — ½ · 4^(2x + 1) = 16 gives 4^(2x + 1) = 32 = 4^(5/2), so 2x + 1 = 5/2 and x = 3/4: the point (3/4, 0).

The answer is the x-intercept of y = k · 4^(px + q) − c. ``check`` bisects on y."""

import math
from fractions import Fraction

PARAMS = {'k': Fraction(1, 2), 'p': 2, 'q': 1, 'c': 16}
ANSWER = (Fraction(3, 4), 0)
VARIANTS = [{'c': 2}, {'k': 2, 'c': 64}, {'p': 1, 'q': -1, 'c': 8}]


def solve(k=Fraction(1, 2), p=2, q=1, c=16):
    t = Fraction(c) / k                               # 4^(px + q) = t, t a power of 2
    e = Fraction(t.numerator.bit_length() - 1 - (t.denominator.bit_length() - 1), 2)
    assert Fraction(2) ** (2 * e) == t
    return ((e - q) / p, 0)


def check(k=Fraction(1, 2), p=2, q=1, c=16):
    y = lambda x: float(k) * 4 ** (p * x + q) - c
    lo, hi = -40.0, 40.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if y(mid) < 0 else (lo, mid)
    assert math.isclose(y(lo), 0, abs_tol=1e-9)
    return (lo, 0)
