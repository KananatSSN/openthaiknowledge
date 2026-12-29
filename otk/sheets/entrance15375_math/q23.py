"""ข้อ 23 — with t = 2ˣ: 4t² − 15t + 9 = 0 has the product of roots 9/4, so the sum of x is log₂(9/4) = 2 log₂(3/2).

``check`` halves intervals of x to find both solutions."""
from math import log2

PARAMS = {'c': 9, 'm': 15}
ANSWER = 1.1699250014423124
VARIANTS = [{'c': 8, 'm': 12}, {'c': 5, 'm': 21}]


def solve(c=9, m=15):
    assert m * m > 16 * c
    return log2(c / 4)


def check(c=9, m=15):
    def f(x):
        return 2 ** (x + 2) + c * 2 ** -x - m
    total = 0
    for out in (-40.0, 40.0):
        inn = log2(c / 4) / 2           # the least value of f
        for _ in range(100):
            mid = (out + inn) / 2
            out, inn = (mid, inn) if f(mid) > 0 else (out, mid)
        total += out
    return total
