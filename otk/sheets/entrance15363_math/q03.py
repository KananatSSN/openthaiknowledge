"""ข้อ 3 — (t − 2)² = 3(t + 16) with t = 3ˣ gives t = 11: the terms are 1/2, 1, 3/2, 2 and S = 5.

``check`` tries whole t and multiplies the powers."""
from math import log

PARAMS = {'n': 4}
ANSWER = 243
VARIANTS = [{'n': 3}, {'n': 8}]


def solve(n=4):
    return round(3 ** (n * (n + 1) / 4), 6)


def check(n=4):
    t = next(t for t in range(3, 1000) if (t - 2) ** 2 == 3 * (t + 16))
    first, step = log(3) / log(9), log((t - 2) / 3) / log(9)
    assert abs(first + 2 * step - log(t + 16) / log(9)) < 1e-12
    return round(3 ** sum(first + k * step for k in range(n)), 6)
