"""ข้อ 10 — 3ˣ⁻² · 91 = 273.

``check`` tries every x; e is the exponent 8."""
from fractions import Fraction

PARAMS = {'v': 273}
ANSWER = 3
VARIANTS = [{'v': 2457}]


def solve(v=273):
    x, k = 2, Fraction(v, 91)
    while k > 1:
        k /= 3
        x += 1
    return x


def check(v=273):
    return next(x for x in range(20) if Fraction(3) ** (x + 2) + 3 ** x + Fraction(3) ** (x - 2) == v)

