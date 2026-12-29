"""ข้อ 30 — C(7, 2)·3/C(10, 3) = 63/120 = 21/40, so 100·21 + 40 = 2,140.

``check`` lists the groups of three."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'boys': 7, 'girls': 3}
ANSWER = 2140
VARIANTS = [{'boys': 5}, {'girls': 5}, {'boys': 6, 'girls': 4}]


def solve(boys=7, girls=3):
    p = Fraction(comb(boys, 2) * girls, comb(boys + girls, 3))
    return 100 * p.numerator + p.denominator


def check(boys=7, girls=3):
    groups = list(combinations('b' * boys + 'g' * girls, 3))
    p = Fraction(sum(g.count('b') == 2 for g in groups), len(groups))
    return 100 * p.numerator + p.denominator
