"""ข้อ 14 — −1 is a root, and 9x³ + 12x² + x − 2 = (x + 1)(9x² + 3x − 2) = (x + 1)(3x + 2)(3x − 1).

The answer is the set of roots as text. ``check`` tests
every fraction that the rational root theorem allows."""
from fractions import Fraction
from math import isqrt

PARAMS = {'a': 9, 'b': 12, 'c': 1, 'd': -2}
ANSWER = '-1, -2/3, 1/3'
VARIANTS = [{'a': 2, 'b': 3, 'c': -2, 'd': -3}, {'a': 4, 'b': 8, 'c': 1, 'd': -3}]


def solve(a=9, b=12, c=1, d=-2):
    p, q, r = a, b - a, c - b + a       # divide by x + 1
    assert r == d
    s = isqrt(q * q - 4 * p * r)
    return ', '.join(str(x) for x in sorted({Fraction(-1), Fraction(-q - s, 2 * p), Fraction(-q + s, 2 * p)}))


def check(a=9, b=12, c=1, d=-2):
    found = {Fraction(s * m, n) for m in range(1, abs(d) + 1) for n in range(1, a + 1) for s in (1, -1)
             if a * (s * m) ** 3 + b * (s * m) ** 2 * n + c * s * m * n * n + d * n ** 3 == 0}
    return ', '.join(str(x) for x in sorted(found))
