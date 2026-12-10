"""ข้อ 13 — n(n − 3)/2 = 35 gives n = 10, whose angles are 144°.

The answer is each angle. ``check`` tries n."""

from fractions import Fraction

PARAMS = {'d': 35}
ANSWER = 144
VARIANTS = [{'d': 20}, {'d': 54}, {'d': 9}]


def solve(d=35):
    import math
    n = (3 + math.isqrt(9 + 8 * d)) // 2
    assert n * (n - 3) // 2 == d
    v = Fraction(180 * (n - 2), n)
    return int(v) if v.denominator == 1 else float(v)


def check(d=35):
    n = next(n for n in range(3, 1000) if n * (n - 3) == 2 * d)
    v = 180 - 360 / n
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
