"""ข้อ 11 — log₇ 3 ≈ 0.56, log₅ 3 ≈ 0.68 and log₇ 10 ≈ 1.18: choice 1.

``b`` is the 5 and ``c`` the 10. The answer lists the right orders. ``check`` finds each logarithm by bisection."""
import math
from fractions import Fraction

PARAMS = {'b': 5, 'c': 10}
ANSWER = (1,)
VARIANTS = [{'c': 2}, {'c': Fraction(7, 2)}, {'b': 9}]


def orders(p, q, r):
    return tuple(i for i, (x, y, z) in enumerate(((p, q, r), (q, p, r), (p, r, q), (r, q, p)), 1) if x < y < z)


def solve(b, c):
    return orders(math.log(3) / math.log(7), math.log(3) / math.log(b), math.log(c) / math.log(7))


def check(b, c):
    def power(base, value):
        lo, hi = -10.0, 10.0
        for _ in range(100):
            t = (lo + hi) / 2
            lo, hi = (t, hi) if base ** t < value else (lo, t)
        return lo
    return orders(power(7, 3), power(b, 3), power(7, c))
