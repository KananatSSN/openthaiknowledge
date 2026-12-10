"""ข้อ 36 — slant 10 and radius 6 give height 8, so (1/3)(3.14)(36)(8) = 301.44 (option 4).

The answer is the volume for slant sl and diameter d. ``check`` sums thin discs."""

from fractions import Fraction

PARAMS = {'sl': 10, 'd': 12, 'pi': '3.14'}
ANSWER = 301.44
VARIANTS = [{'sl': 13, 'd': 10}, {'sl': 17, 'd': 16}, {'sl': 5, 'd': 6}]
TOL = 1e-6


def solve(sl=10, d=12, pi='3.14'):
    import math
    r = Fraction(d, 2)
    h = math.isqrt(sl * sl - int(r * r)) if (r * r).denominator == 1 else None
    assert h is not None and h * h == sl * sl - r * r
    v = Fraction(pi) * r * r * h / 3
    return int(v) if v.denominator == 1 else float(v)


def check(sl=10, d=12, pi='3.14'):
    import math
    r = d / 2
    h = math.sqrt(sl * sl - r * r)
    N = 100000
    return sum((r * (1 - (i + 0.5) / N)) ** 2 * (h / N) for i in range(N)) * float(Fraction(pi))
