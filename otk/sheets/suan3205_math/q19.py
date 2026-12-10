"""ข้อ 19 — 1.1% of 1,100 baht is 12.1 baht (option 4; the printed worked answer marks 1.21 though it computes 12.1).

The answer is the interest. Rates are in tenths of a percent. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'p': 1100, 'rate': 11}
ANSWER = 12.1
VARIANTS = [{'p': 2000}, {'rate': 15}, {'p': 500, 'rate': 20}]
TOL = 1e-9
NOTE = 'The printed worked answer computes 12.1 but marks choice 2 (1.21).'


def solve(p=1100, rate=11):
    return float(Fraction(p * rate, 1000))


def check(p=1100, rate=11):
    return round(p * rate / 10 / 100, 9)
