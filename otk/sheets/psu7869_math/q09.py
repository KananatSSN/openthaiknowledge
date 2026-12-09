"""ข้อ 9 — plastic bags (41%) and foam (22%) are 63% of 250,800 = 158,004 pieces; at least 10% of that is 15,800.4, so 15,801.

The answer is the least whole count. ``check`` counts up."""

from fractions import Fraction

PARAMS = {'total': 250800, 'pcts': (41, 22), 'keep': 10}
ANSWER = 15801
VARIANTS = [{'keep': 20}, {'pcts': (41,)}, {'total': 100000}]


def solve(total=250800, pcts=(41, 22), keep=10):
    import math
    return math.ceil(Fraction(total * sum(pcts) * keep, 10000))


def check(total=250800, pcts=(41, 22), keep=10):
    need = Fraction(total * sum(pcts), 100) * keep / 100
    n = 0
    while n < need:
        n += 1
    return n
