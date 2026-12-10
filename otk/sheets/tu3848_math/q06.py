"""ข้อ 6 — with u = x + 1/x and v = y + 1/y: u + v = 9 and u² + v² = 53, so uv = 14 and the sum is u³ + v³ − 2(u + v) = 351 − 18 =
333.

The answer is the value. ``check`` finds real x and y and adds the terms in floats."""

from fractions import Fraction

PARAMS = {'s1': 9, 's2': 49}
ANSWER = 333
VARIANTS = [{'s1': 10, 's2': 54}, {'s1': 8, 's2': 30}, {'s1': 11, 's2': 57}]
TOL = 1e-6


def solve(s1=9, s2=49):
    p = s2 + 4
    q = Fraction(s1 * s1 - p, 2)
    v = s1 ** 3 - 3 * q * s1 - 2 * s1
    return int(v) if v.denominator == 1 else float(v)


def check(s1=9, s2=49):
    import math
    p = s2 + 4
    q = (s1 * s1 - p) / 2
    disc = math.sqrt(s1 * s1 - 4 * q)
    u, w = (s1 + disc) / 2, (s1 - disc) / 2
    x = (u + math.sqrt(u * u - 4)) / 2
    y = (w + math.sqrt(w * w - 4)) / 2
    v = x ** 3 + y ** 3 + x ** -3 + y ** -3 + x + y + 1 / x + 1 / y
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
