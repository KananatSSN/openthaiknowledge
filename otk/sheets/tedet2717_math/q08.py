"""ข้อ 8 — 3/5 = 0.6. The answer is the option number.

``check`` compares all in units of 1/5000; o lists numerator and denominator."""
from fractions import Fraction

PARAMS = {'o': ((65, 100), (3, 5), (603, 1000), (5, 8), (605, 1000))}
ANSWER = 2
VARIANTS = [{'o': ((65, 100), (7, 10), (603, 1000), (5, 8), (605, 1000))}]


def solve(o=((65, 100), (3, 5), (603, 1000), (5, 8), (605, 1000))):
    v = [Fraction(*x) for x in o]
    return v.index(min(v)) + 1


def check(o=((65, 100), (3, 5), (603, 1000), (5, 8), (605, 1000))):
    units = [5000 * n // d for n, d in o]
    return next(k for k, u in enumerate(units, 1) if all(u <= w for w in units))

