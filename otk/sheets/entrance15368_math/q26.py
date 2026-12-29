"""ข้อ 26 — the mean is 167.5, with 3 below it: 1 − C(5, 2)/C(8, 2).

``check`` lists the pairs."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

PARAMS = {'last': 185}
ANSWER = F(9, 14)
VARIANTS = [{'last': 199}, {'last': 225}]
_PAY = (150, 152, 158, 168, 170, 177, 180)


def solve(last=185):
    mean = F(sum(_PAY) + last, 8)
    return 1 - F(comb(8 - sum(w < mean for w in _PAY), 2), 28)


def check(last=185):
    data = (*_PAY, last)
    pairs = list(combinations(data, 2))
    return F(sum(8 * min(p) < sum(data) for p in pairs), len(pairs))
