"""ข้อ 18 — The numbers are 16 and 4, so the quotient is 4.

``check`` tries the pairs; p is the 64."""
from math import isqrt

PARAMS = {'p': 64}
ANSWER = 4
VARIANTS = [{'p': 36}]


def solve(p=64):
    r = isqrt(100 - p)
    return (10 + r) // (10 - r)


def check(p=64):
    return next((20 - a) // a for a in range(1, 11) if a * (20 - a) == p and (20 - a) % a == 0)

