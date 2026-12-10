"""ข้อ 37 — 4πr² = 64π gives r = 4; half the ball holds (2/3)(3.14)(64) = 133.97… (option 1).

The answer is the hemisphere's volume for surface kπ. ``check`` sums thin discs."""

from fractions import Fraction

PARAMS = {'k': 64, 'pi': '3.14'}
ANSWER = 133.97333333333333
VARIANTS = [{'k': 36}, {'k': 100}, {'k': 144}]
TOL = 1e-6


def solve(k=64, pi='3.14'):
    import math
    r = math.isqrt(k // 4)
    assert 4 * r * r == k
    v = Fraction(2, 3) * Fraction(pi) * r ** 3
    return int(v) if v.denominator == 1 else float(v)


def check(k=64, pi='3.14'):
    import math
    r = math.sqrt(k / 4)
    N = 100000
    return sum((r * r - ((i + 0.5) / N * r) ** 2) * (r / N) for i in range(N)) * float(Fraction(pi))
