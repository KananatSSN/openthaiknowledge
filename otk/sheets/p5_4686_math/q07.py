"""ข้อ 7 — 12/25 is 48%, not 12% (option 4); the other three equalities hold.

The answer is the 1-based option whose equality is false; each option is (numerator, denominator, claimed percent). ``check`` cross-multiplies."""

from fractions import Fraction

PARAMS = {'opts': [(14, 25, 56), (1, 5, 20), (9, 50, 18), (12, 25, 12)]}
ANSWER = 4
VARIANTS = [{'opts': [(12, 25, 12), (14, 25, 56), (1, 5, 20), (9, 50, 18)]}, {'opts': [(14, 25, 56), (1, 5, 25), (9, 50, 18), (12, 25, 48)]}, {'opts': [(3, 4, 75), (7, 20, 35), (2, 5, 40), (3, 10, 33)]}]


def solve(opts=[(14, 25, 56), (1, 5, 20), (9, 50, 18), (12, 25, 12)]):
    for i, (a, b, c) in enumerate(opts):
        if Fraction(a, b) != Fraction(c, 100):
            return i + 1
    return None


def check(opts=[(14, 25, 56), (1, 5, 20), (9, 50, 18), (12, 25, 12)]):
    bad = [i + 1 for i, (a, b, c) in enumerate(opts) if a * 100 != c * b]
    return bad[0] if len(bad) == 1 else None
