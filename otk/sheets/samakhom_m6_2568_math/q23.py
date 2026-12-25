"""ข้อ 23 — the circle round (0, c) that touches y = 2x² has r² = c/2 − 1/16: r = ¾ for A; for B above it r = 5/4 and k = 13/4: 1304.

``a`` and ``c`` are the 2 and 5/4. ``check`` measures the distance to the curve and finds k by bisection."""
import math
from fractions import Fraction

PARAMS = {'a': 2, 'c': Fraction(5, 4)}
ANSWER = 1304
VARIANTS = [{'c': Fraction(13, 4)}, {'a': 1, 'c': Fraction(5, 2)}, {'a': 1, 'c': Fraction(13, 2)}]


def solve(a, c):
    r2 = c / a - Fraction(1, 4 * a * a)
    r = Fraction(math.isqrt(r2.numerator), math.isqrt(r2.denominator))
    assert r * r == r2
    # r_B² − r² = (k − c)/a = (r + r_B)/a, so r_B = r + 1/a
    k = c + 2 * r + Fraction(1, a)
    return 100 * k.numerator + k.denominator


def check(a, c):
    def reach(m):                                         # from (0, m) to the curve
        lo, hi = math.sqrt(m / a) / 3, math.sqrt(m / a)
        d = lambda x: math.hypot(x, a * x * x - m)
        for _ in range(200):
            p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            lo, hi = (p, hi) if d(p) > d(q) else (lo, q)
        return d(lo)
    c = float(c)
    r = reach(c)
    lo, hi = c + r, c + 100 * r
    for _ in range(100):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if k - c < r + reach(k) else (lo, k)
    k = Fraction(lo).limit_denominator(100)
    assert abs(k - lo) < 1e-6
    return 100 * k.numerator + k.denominator
