"""ข้อ 20 — 4 · 5 mixed pairs out of C(9, 2) = 36 give 5/9.

``check`` lists the pairs."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'boys': 4, 'girls': 5}
ANSWER = Fraction(5, 9)
VARIANTS = [{'boys': 3}, {'girls': 7}, {'boys': 6, 'girls': 6}]


def solve(boys=4, girls=5):
    return Fraction(boys * girls, comb(boys + girls, 2))


def check(boys=4, girls=5):
    pairs = list(combinations('b' * boys + 'g' * girls, 2))
    return Fraction(sum(a != b for a, b in pairs), len(pairs))
