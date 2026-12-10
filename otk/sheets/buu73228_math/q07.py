"""ข้อ 3.2 — (x² + 3x)/(x² + 4x + 3) = x/(x + 1) after cancelling x + 3, so the limit at −3 is 3/2.

The answer is the limit of (x² + ax)/(x² + (a + 1)x + a) at −a. ``check`` evaluates near −a."""

from fractions import Fraction

PARAMS = {'a': 3}
ANSWER = 1.5
VARIANTS = [{'a': 2}, {'a': 5}, {'a': -4}]
TOL = 1e-6


def solve(a=3):
    v = Fraction(-a, 1 - a)
    return int(v) if v.denominator == 1 else float(v)


def check(a=3):
    from otk.sheets.buu73217_math._num import near
    return near(lambda x: (x * x + a * x) / (x * x + (a + 1) * x + a), -a)
