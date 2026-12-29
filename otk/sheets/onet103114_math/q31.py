"""ข้อ 31 — Choose which 2 of the 4 tosses are heads: C(4, 2) = 6.

``check`` lists the 16 results."""
from itertools import product
from math import comb

PARAMS = {'tosses': 4, 'heads': 2}
ANSWER = 6
VARIANTS = [{'tosses': 5}, {'heads': 3}, {'tosses': 6, 'heads': 3}]


def solve(tosses=4, heads=2):
    return comb(tosses, heads)


def check(tosses=4, heads=2):
    return sum(t.count('H') == heads for t in product('HT', repeat=tosses))
