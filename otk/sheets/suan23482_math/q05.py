"""ข้อ 5 — inside out: 0.00001 ÷ 0.01 = 0.001, 0.0001 ÷ 0.001 = 0.1, 0.001 ÷ 0.1 = 0.01 and 0.01 ÷ 0.01 = 1.

The answer is the value. ``e`` are the exponents of the four powers of ten (−2, −3, −4, −5) and the last divisor's. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'e': (-2, -3, -4, -5, -2)}
ANSWER = 1
VARIANTS = [{'e': (-1, -3, -4, -5, -2)}, {'e': (-2, -3, -4, -5, -3)}, {'e': (-3, -3, -4, -5, -2)}]


def solve(e=(-2, -3, -4, -5, -2)):
    p = lambda k: Fraction(10) ** k
    v = p(e[0]) / (p(e[1]) / (p(e[2]) / (p(e[3]) / p(e[4]))))
    return int(v) if v.denominator == 1 else float(v)


def check(e=(-2, -3, -4, -5, -2)):
    v = 10.0 ** e[0] / (10.0 ** e[1] / (10.0 ** e[2] / (10.0 ** e[3] / 10.0 ** e[4])))
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
