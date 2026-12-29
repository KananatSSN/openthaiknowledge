"""ข้อ 11 — a holds 3 and 5 but not 7, and 105 = 3 · 5 · 7.

``check`` works out the divisor for many a."""
from math import gcd

PARAMS = {'base': 15, 'without': 7}
ANSWER = 15
VARIANTS = [{'base': 21, 'without': 5}, {'base': 35, 'without': 3}]


def solve(base=15, without=7):
    return 105 // without


def check(base=15, without=7):
    values = {gcd(a, 105) for a in range(base, 5000, base) if gcd(a, without) == 1}
    out, = values
    return out
