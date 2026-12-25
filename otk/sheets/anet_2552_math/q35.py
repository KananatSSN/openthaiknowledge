"""ข้อ 35 — s = 0.5m and m + s = 45 give m = 30, s = 15, so ข has 30 + 22.5 = 52.5.

``cv``, ``za``, ``zb`` and ``a`` are the 0.5, 1, 1.5 and 45. ``check`` tries means in tenths."""
from fractions import Fraction

PARAMS = {'cv': Fraction(1, 2), 'za': 1, 'zb': Fraction(3, 2), 'a': 45}
ANSWER = Fraction(105, 2)
VARIANTS = [{'zb': 0}, {'zb': -1, 'a': 60}, {'cv': Fraction(1, 4), 'a': 50}]


def solve(cv, za, zb, a):
    return a * (1 + cv * zb) / (1 + cv * za)


def check(cv, za, zb, a):
    for k in range(1, 5000):
        m = Fraction(k, 10)
        if (a - m) / (cv * m) == za:
            return m + zb * cv * m
    return None
