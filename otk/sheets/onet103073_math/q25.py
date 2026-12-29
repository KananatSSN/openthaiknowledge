"""ข้อ 25 — 20(30.4 − 29.6) = 16 kg.

``check`` compares the two totals."""
from fractions import Fraction

PARAMS = {'people': 20, 'before': (304, 10), 'after': (296, 10)}
ANSWER = 16
VARIANTS = [{'people': 25}, {'after': (289, 10)}, {'before': (320, 10), 'after': (301, 10)}]


def solve(people=20, before=(304, 10), after=(296, 10)):
    return people * (Fraction(*before) - Fraction(*after))


def check(people=20, before=(304, 10), after=(296, 10)):
    total, new = (sum([Fraction(*m)] * people) for m in (before, after))
    return total - new
