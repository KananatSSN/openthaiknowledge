"""ข้อ 28 — 26.7 < x ≤ 30.8 and x has no factor 2 or 5: 27 or 29.

``check`` tests all whole numbers; m is the 11."""
from math import gcd

PARAMS = {'m': 11}
ANSWER = 345
VARIANTS = [{'m': 10}]


def solve(m=11):
    top = 400 // (2 * m - 9)
    while gcd(top, 200) > 1:
        top -= 1
    return 5 * top + 200


def check(m=11):
    best = [x + 4 * x + 200 for x in range(-900, 901) if x and gcd(x, 4 * x + 200) == 1 and m - 0.5 <= (4 * x + 200) / x < m + 0.5]
    return max(best)

