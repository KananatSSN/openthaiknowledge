"""ข้อ 1 — 14/4 = 3.5 and 3.5 · 69.5 = 243.25.

``check`` finds the price of one gigabyte first; n is the 14."""
from fractions import Fraction

PARAMS = {'n': 14}
ANSWER = 243.25
TOL = 1e-09
VARIANTS = [{'n': 10}]


def solve(n=14):
    return 69.5 * n / 4


def check(n=14):
    one = Fraction(139, 2) / 4
    return float(sum(one for _ in range(n)))

