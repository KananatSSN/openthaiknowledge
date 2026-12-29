"""ข้อ 26 — |a| = −a holds for a ≤ 0: 10 of the 15 members, 2/3.

``check`` tests each member."""
from fractions import Fraction

PARAMS = {'lo': -9, 'hi': 5}
ANSWER = Fraction(2, 3)
VARIANTS = [{'lo': -4}, {'hi': 20}, {'lo': -7, 'hi': 7}]


def solve(lo=-9, hi=5):
    return Fraction(1 - lo, hi - lo + 1)


def check(lo=-9, hi=5):
    S = range(lo, hi + 1)
    return Fraction(sum(abs(a) + a == 0 for a in S), len(S))
