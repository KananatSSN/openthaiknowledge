"""ข้อ 3 — cos a cos b = (5/6 + 2/5)/2 and sin a sin b = (5/6 − 2/5)/2: the quotient is 13/37.

``check`` finds a and b with arccosines; d is cos(a − b)."""
from math import acos, tan

PARAMS = {'d': 5 / 6}
ANSWER = 13 / 37
VARIANTS = [{'d': 3 / 5}]


def solve(d=5 / 6):
    return (d - 2 / 5) / (d + 2 / 5)


def check(d=5 / 6):
    plus, minus = acos(2 / 5), acos(d)
    return tan((plus + minus) / 2) * tan((plus - minus) / 2)
