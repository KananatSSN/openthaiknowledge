"""ข้อ 25 — Of the 8 equally likely families, BBG, BGB and GBB have exactly two boys: 3/8.

``check`` lists the families."""
from fractions import Fraction
from itertools import product
from math import comb

PARAMS = {'children': 3, 'boys': 2}
ANSWER = Fraction(3, 8)
VARIANTS = [{'boys': 3}, {'children': 4}, {'children': 5, 'boys': 1}]


def solve(children=3, boys=2):
    return Fraction(comb(children, boys), 2 ** children)


def check(children=3, boys=2):
    families = list(product('BG', repeat=children))
    return Fraction(sum(f.count('B') == boys for f in families), len(families))
