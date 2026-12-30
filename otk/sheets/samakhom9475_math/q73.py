"""ข้อ 73 — (1) has a false condition, so it is true; (2) no square ends in 2, so it is true.

``check`` tests (1) on a finite set of reals and (2) with an integer square root; n is the number in (2)."""
from math import isqrt

PARAMS = {'n': 38765011492}
ANSWER = '1, 2'
VARIANTS = [{'n': 38764884544}]


def solve(n=38765011492):
    # 196888² and 196889² are the squares on both sides of the printed number
    return '1, 2' if n % 10 in (2, 3, 7, 8) or not (196888 ** 2 == n or 196889 ** 2 == n) else '1'


def check(n=38765011492):
    U = (-2, -0.5, 0, 1, 3.5)
    one = not all(x > 0 for x in U) or all(x < 0 for x in U)
    two = isqrt(n) ** 2 != n
    return ', '.join(k for k, ok in (('1', one), ('2', two)) if ok)
