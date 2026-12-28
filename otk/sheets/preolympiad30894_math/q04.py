"""ข้อ 4 — ¾g − 20 = 13 gives g = 44.

``boys`` is ``less`` below num/den of the girls. ``check`` tries numbers of girls."""
from fractions import Fraction

PARAMS = {'boys': 13, 'less': 20, 'num': 3, 'den': 4}
ANSWER = 44
VARIANTS = [{'boys': 16}, {'less': 11}, {'num': 2, 'den': 5, 'less': 7}]


def solve(boys=13, less=20, num=3, den=4):
    return Fraction((boys + less) * den, num)


def check(boys=13, less=20, num=3, den=4):
    return next(g for g in range(1, 1000) if num * g == den * (boys + less))
