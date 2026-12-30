"""ข้อ 23 — 4s = 2L + 4 and 4s(L + s) = 260: tiles of 5 by 8.

``check`` tries the sizes; a is the 260."""
from math import isqrt

PARAMS = {'a': 260}
ANSWER = 40
VARIANTS = [{'a': 532}]


def solve(a=260):
    s = (2 + isqrt(4 + 3 * a)) // 6
    return s * (2 * s - 2)


def check(a=260):
    for s in range(1, 60):
        for long in range(s, 60):
            if 4 * s == 2 * long + 4 and 6 * s * long + 4 * s == a:
                return s * long
    return None

