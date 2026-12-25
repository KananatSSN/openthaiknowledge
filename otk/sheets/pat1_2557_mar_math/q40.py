"""ข้อ 40 — a + b = 20 and a² + b² = 5(40 + 49) − 83 = 362 give a = 1, b = 19: 2 + 19 = 21.

The mean is ``mean`` and the variance ``var``. ``check`` tries whole a and b."""
from fractions import Fraction
from math import isqrt

PARAMS = {'mean': 7, 'var': 40}
ANSWER = 21
VARIANTS = [{'mean': 6, 'var': Fraction(76, 5)}, {'mean': 5, 'var': Fraction(58, 5)}, {'mean': 5, 'var': 16}]


def solve(mean, var):
    s = 5 * mean - 15
    q = 5 * (var + mean * mean) - 83
    gap = isqrt(int(2 * q - s * s))                      # b − a
    return Fraction(s - gap, 2) + s


def check(mean, var):
    for a in range(-40, 4):
        for b in range(7, 80):
            data = (a, 3, 5, 7, b)
            if sum(data) == 5 * mean and sum((v - mean) ** 2 for v in data) == 5 * var:
                return 2 * a + b
    return None
