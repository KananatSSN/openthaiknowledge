"""ข้อ 47 — With s = √(2x − 1): |s − 1| + 2s² = 5 gives s = 3/2, x = 13/8 and 169 + 64 = 233.

``check`` bisects the printed equation."""
from fractions import Fraction
from math import isqrt, log, sqrt

PARAMS = {'t': 5}
ANSWER = 233
VARIANTS = [{'t': 9}]


def solve(t=5):
    # 2s² + s − (t + 1) = 0
    s = Fraction(-1 + isqrt(1 + 8 * (t + 1)), 4)
    assert 2 * s * s + s == t + 1
    x = (s * s + 1) / 2
    return x.numerator ** 2 + x.denominator ** 2


def check(t=5):
    def left(x):
        return sqrt(max(0, 2 * x - sqrt(8 * x - 4))) + x ** (log(2 * (2 * x - 1)) / log(x))
    lo, hi = 1.001, 50.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if left(x) < t else (lo, x)
    # nothing to the left of 1
    assert max(left(0.5 + k / 1000) for k in range(1, 499)) < t
    x = Fraction(lo).limit_denominator(1000)
    return x.numerator ** 2 + x.denominator ** 2
