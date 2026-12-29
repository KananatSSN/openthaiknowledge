"""ข้อ 41 — C(4, 3)/16 = 1/4, the same as one even among four dice, two tails of two coins, and three odd in four throws.

``check`` lists the outcomes."""
from fractions import Fraction as F
from itertools import product

PARAMS = {'coins': 2}                           # all of them tails in event 2
ANSWER = '5'
VARIANTS = [{'coins': 3}]


def solve(coins=2):
    return '5' if 2 ** coins == 4 else '1, 3'


def check(coins=2):
    D = [sum(v % 2 for v in t) for t in product(range(1, 7), repeat=4)]
    p = F(D.count(3), len(D))
    C = [set(t) == {'T'} for t in product('HT', repeat=coins)]
    t = (F(sum(4 - d == 1 for d in D), len(D)) == p, F(sum(C), len(C)) == p, F(D.count(3), len(D)) == p)
    if all(t):
        return '5'
    return '4' if t[0] and t[1] else ', '.join(str(i) for i, v in enumerate(t, 1) if v)
