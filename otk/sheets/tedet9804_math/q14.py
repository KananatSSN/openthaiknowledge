"""ข้อ 14 — 29.5% of 1,000 and 23% of 800.

``check`` counts the people; p is the 35.8% in tenths."""
from fractions import Fraction

PARAMS = {'p': 358}
ANSWER = 111
VARIANTS = [{'p': 338}]


def solve(p=358):
    return Fraction(1000 * (1000 - 398 - 307) - 800 * (1000 - 412 - p), 1000)


def check(p=358):
    before = 1000 - 398 - 307
    people = 1000 - 1000 * 20 // 100
    older = Fraction(people * 412, 1000) + Fraction(people * p, 1000)
    return before - (people - older)

