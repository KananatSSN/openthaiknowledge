"""ข้อ 4 — a/b − b/a is largest with a = 9, b = 1: 9 − 1/9 = 80/9.

The answer is the maximum. ``solve`` takes the largest and smallest non-zero digits; ``check`` tries all pairs."""

from fractions import Fraction

PARAMS = {'lo': 1, 'hi': 9}
ANSWER = 80 / 9
VARIANTS = [{'hi': 5}, {'lo': 2}, {'lo': 3, 'hi': 7}]
TOL = 1e-12


def solve(lo=1, hi=9):
    return float(Fraction(hi, lo) - Fraction(lo, hi))


def check(lo=1, hi=9):
    return float(max(Fraction(a, b) - Fraction(b, a) for a in range(lo, hi + 1) for b in range(lo, hi + 1)))
