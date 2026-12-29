"""ข้อ 21 — A day is good with probability (5 + 1)/32 = 3/16, so X ∼ B(30, 3/16).

The answer is (n, p). ``check`` lists the 32 bakings."""
from fractions import Fraction
from itertools import product
from math import comb

PARAMS = {'pieces': 5, 'need': 4, 'days': 30}
ANSWER = (30, Fraction(3, 16))
VARIANTS = [{'need': 3}, {'pieces': 6}, {'days': 31, 'need': 5}]


def solve(pieces=5, need=4, days=30):
    return (days, Fraction(sum(comb(pieces, k) for k in range(need, pieces + 1)), 2 ** pieces))


def check(pieces=5, need=4, days=30):
    bakes = list(product((0, 1), repeat=pieces))
    return (days, Fraction(sum(sum(b) >= need for b in bakes), len(bakes)))
