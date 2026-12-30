"""ข้อ 25 — m = 30 at least and n = 13 at most: 17.

``check`` tests all the numbers; c is the 120."""
from math import isqrt

PARAMS = {'c': 120}
ANSWER = 17
VARIANTS = [{'c': 90}]


def solve(c=120):
    k = c
    for p in (2, 3, 5, 7):
        while k % (p * p) == 0:
            k //= p * p
    return k - max(15 - 2 * j * j for j in (1, 2))


def check(c=120):
    good_m = [m for m in range(1, 200) if isqrt(c * m) ** 2 == c * m]
    good_n = [n for n in range(1, 15) if isqrt(750 - 50 * n) ** 2 == 750 - 50 * n]
    return min(m - n for m in good_m for n in good_n)

