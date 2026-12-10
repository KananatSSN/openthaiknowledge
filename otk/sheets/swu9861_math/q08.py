"""ข้อ 8 — 64 times the area means 8 times the radius, so the circumferences are 1 : 8.

The answer is the ratio. ``check`` searches the second radius."""

from fractions import Fraction

PARAMS = {'r': 6, 'k': 64}
ANSWER = (1, 8)
VARIANTS = [{'k': 9}, {'k': 25}, {'r': 3, 'k': 100}]


def solve(r=6, k=64):
    import math
    s = math.isqrt(k)
    assert s * s == k
    return (1, s)


def check(r=6, k=64):
    R = next(R for R in range(1, 10 ** 4) if R * R == k * r * r)
    q = Fraction(2 * r, 2 * R)
    return (q.numerator, q.denominator)
