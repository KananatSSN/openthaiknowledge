"""ข้อ 3 — 4 * 5 = 40 − 13 = 27 and 27 ⊕ 6 = 30/5 = 6.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': 4, 'b': 5, 'd': 6}
ANSWER = 6
VARIANTS = [{'d': 4}, {'a': 3}, {'b': 6, 'd': 7}]


def solve(a=4, b=5, d=6):
    s = 2 * a * b - 13
    v = Fraction(s + 3, d - 1)
    return int(v) if v.denominator == 1 else float(v)


def check(a=4, b=5, d=6):
    star = lambda x, y: 2 * x * y - 13
    op = lambda c, e: (c + 3) / (e - 1)
    v = op(star(a, b), d)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
