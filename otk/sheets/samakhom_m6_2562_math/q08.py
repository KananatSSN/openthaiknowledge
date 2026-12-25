"""ข้อ 8 — P(x) = 1 + (x − 1)(x − 2)…(x − 2019)/2019!, so P(2019 + r) = 1 + C(2018 + r, 2019): r = 2 gives 1 + 2020.

``n`` is the 2019. ``check`` goes on with differences: the 2019th difference stays the same."""
from math import comb

PARAMS = {'n': 2019}
ANSWER = 2
VARIANTS = [{'n': 5}, {'n': 40}, {'n': 3}]


def solve(n):
    r = 1
    while 1 + comb(n - 1 + r, n) != n + r:
        r += 1
    return r


def check(n):
    last = [2] + [1] * n                                  # at n + 1: the value and its 1st, 2nd, … differences
    r = 1
    while last[0] != n + r and r < 50:
        for k in range(n - 1, -1, -1):
            last[k] += last[k + 1]
        r += 1
    return r
