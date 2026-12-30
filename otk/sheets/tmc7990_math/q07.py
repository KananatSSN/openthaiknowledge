"""ข้อ 7 — 2022 · 2565 is not a square, so only (0, 0) fits.

``check`` searches x up to 20000; b is the 2565."""
from math import isqrt

PARAMS = {'b': 2565}
ANSWER = '1'
VARIANTS = [{'b': 8088}]


def solve(b=2565):
    return 'อนันต์' if isqrt(2022 * b) ** 2 == 2022 * b else '1'


def check(b=2565):
    count = 0
    for x in range(20001):
        q, r = divmod(2022 * x * x, b)
        count += r == 0 and isqrt(q) ** 2 == q
    return '1' if count == 1 else 'อนันต์'
