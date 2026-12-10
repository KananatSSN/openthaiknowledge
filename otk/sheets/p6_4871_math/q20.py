"""ข้อ 20 — radius 42: 3.14 × 42 × 42 = 5538.96 m² (option 3).

The answer is the area for diameter d. The item asks for the way to compute it; the answer records the value of the keyed expression. ``check`` counts grid squares."""

from fractions import Fraction

PARAMS = {'d': 84, 'pi': '3.14'}
ANSWER = 5538.96
VARIANTS = [{'d': 40}, {'d': 10}, {'d': 100}]
TOL = 1e-3


def solve(d=84, pi='3.14'):
    v = Fraction(pi) * Fraction(d, 2) ** 2
    return int(v) if v.denominator == 1 else float(v)


def check(d=84, pi='3.14'):
    import math
    r = d / 2
    N = 2000
    h = 2 * r / N
    cnt = sum(1 for i in range(N) for j in range(N) if (-r + (i + 0.5) * h) ** 2 + (-r + (j + 0.5) * h) ** 2 < r * r)
    return cnt * h * h * float(Fraction(pi)) / math.pi
