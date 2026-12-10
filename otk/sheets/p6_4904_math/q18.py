"""ข้อ 18 — 26% of 300 rai is 78 rai of morning glory (option 1).

The answer is the area for share p of total T. ``check`` divides first."""

from fractions import Fraction

PARAMS = {'T': 300, 'p': 26}
ANSWER = 78
VARIANTS = [{'p': 35}, {'T': 500}, {'T': 250, 'p': 12}]
TOL = 1e-9


def solve(T=300, p=26):
    v = Fraction(T * p, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(T=300, p=26):
    return T / 100 * p
