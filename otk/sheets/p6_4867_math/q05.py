"""ข้อ 5 — 11 : 25 = 44 : 100 = 44% (option 1).

The answer is the percentage. ``check`` scales to 100."""

from fractions import Fraction

PARAMS = {'a': 11, 'b': 25}
ANSWER = 44
VARIANTS = [{'a': 7}, {'b': 20}, {'a': 3, 'b': 8}]
TOL = 1e-9


def solve(a=11, b=25):
    v = Fraction(100 * a, b)
    return int(v) if v.denominator == 1 else float(v)


def check(a=11, b=25):
    return a / b * 100
