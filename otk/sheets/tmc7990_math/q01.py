"""ข้อ 1 — √3(2 + 3 + 4 + 5 + 6) = 20√3 = √1200, between 34 and 35.

``check`` adds the roots; last is the 108."""
from math import ceil, isqrt, sqrt

PARAMS = {'last': 108}
ANSWER = 35
VARIANTS = [{'last': 147}]


def solve(last=108):
    k = 14 + isqrt(last // 3)
    return isqrt(3 * k * k - 1) + 1


def check(last=108):
    return ceil(sum(sqrt(n) for n in (12, 27, 48, 75, last)))
