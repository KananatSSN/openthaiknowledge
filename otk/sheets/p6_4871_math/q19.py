"""ข้อ 19 — the horse grazes a circle of radius 20: 3.14 × 20 × 20 = 1256 m² (option 3).

The answer is the area. The item asks for the way to compute it; the answer records the value of the keyed expression. ``check`` counts grid squares."""

from fractions import Fraction

PARAMS = {'r': 20, 'pi': '3.14'}
ANSWER = 1256
VARIANTS = [{'r': 10}, {'r': 15}, {'r': 7}]
TOL = 1e-3


def solve(r=20, pi='3.14'):
    v = Fraction(pi) * r * r
    return int(v) if v.denominator == 1 else float(v)


def check(r=20, pi='3.14'):
    import math
    N = 2000
    h = 2 * r / N
    cnt = sum(1 for i in range(N) for j in range(N) if (-r + (i + 0.5) * h) ** 2 + (-r + (j + 0.5) * h) ** 2 < r * r)
    return cnt * h * h * float(Fraction(pi)) / math.pi
