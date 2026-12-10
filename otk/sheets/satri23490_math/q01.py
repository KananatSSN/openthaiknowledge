"""ข้อ 1 — inside out: 38 ÷ 19 − 14 ÷ 7 = 0, so 10 + 0 − 6 = 4, 57 × 4 = 228 and (21 − 14 + 228)/47 = 5.

The answer is the value. ``check`` evaluates with floats."""

from fractions import Fraction

PARAMS = {'a': 21, 'b': 14, 'c': 57, 'd': 47}
ANSWER = 5
VARIANTS = [{'d': 5}, {'c': 104, 'd': 49}, {'a': 33, 'd': 247}]


def solve(a=21, b=14, c=57, d=47):
    inner = Fraction(38, 19) - Fraction(14, 7)
    v = (a - b + c * (10 + 4 * inner - 3 * 2)) / Fraction(d)
    return int(v) if v.denominator == 1 else float(v)


def check(a=21, b=14, c=57, d=47):
    v = (a - b + c * (10 + 4 * (38 / 19 - 14 / 7) - 3 * 2)) / d
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
