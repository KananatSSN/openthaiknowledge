"""ข้อ 29 — base 1: x = 3, ⅔. Exponent 0: x = −1, −⅓ (the base is not 0). Base −1: x = 1 with exponent 8, but x = 8/3 has exponent 33. Five numbers.

The 1 of the exponent is ``e``. ``check`` tests all thirds."""
import math
from fractions import Fraction
from math import isqrt

PARAMS = {'e': 1}
ANSWER = 5
VARIANTS = [{'e': 2}, {'e': 0}, {'e': -4}]


def solve(e):
    def roots(b, c):                                      # of 3x² + bx + c
        d = b * b - 12 * c
        if d < 0:
            return set()
        assert isqrt(d) ** 2 == d
        return {Fraction(-b + s * isqrt(d), 6) for s in (1, -1)}
    base = lambda x: 3 * x * x - 11 * x + 7
    power = lambda x: 3 * x * x + 4 * x + e
    return len(roots(-11, 6) | {x for x in roots(4, e) if base(x)} | {x for x in roots(-11, 8) if power(x) % 2 == 0})


def check(e):
    count = 0
    for k in range(-60, 61):
        b, p = Fraction(k * k, 3) - Fraction(11 * k, 3) + 7, Fraction(k * k, 3) + Fraction(4 * k, 3) + e
        if b > 0:
            count += abs(float(p) * math.log(b)) < 1e-9
        elif b < 0 and p.denominator == 1:
            count += b ** int(p) == 1
    return count
