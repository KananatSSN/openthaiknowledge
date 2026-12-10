"""ข้อ 2.7 — x⁴ + x²y² + y⁴ = (x² + xy + y²)(x² − xy + y²), so x² − xy + y² = 16; adding 12 gives 2(x² + y²) = 28: 14.

The answer is x² + y². ``check`` finds real x, y numerically."""

from fractions import Fraction

PARAMS = {'big': 192, 'small': 12}
ANSWER = 14
VARIANTS = [{'big': 108, 'small': 9}, {'big': 21, 'small': 7}, {'big': 400, 'small': 20}]


def solve(big=192, small=12):
    other = Fraction(big, small)
    v = (other + small) / 2
    return int(v) if v.denominator == 1 else float(v)


def check(big=192, small=12):
    import math
    # with s = x² + y² and p = xy: s + p = small, s² − p² = big
    for i in range(0, 400000):
        s = i / 1000
        p = small - s
        if abs(s * s - p * p - big) < 1e-6 and s >= 2 * abs(p):
            assert math.isfinite(s)
            return int(round(s)) if abs(s - round(s)) < 1e-6 else s
    return None
