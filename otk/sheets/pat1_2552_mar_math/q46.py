"""ข้อ 46 — 1 + 2 + … + 100 = 5050, so term 5060 is the 10th of the next group: 10.

5060 is ``n``. ``check`` writes the groups."""
from math import isqrt

PARAMS = {'n': 5060}
ANSWER = 10
VARIANTS = [{'n': 1}, {'n': 5050}, {'n': 5051}]


def solve(n):
    k = (isqrt(8 * n - 7) - 1) // 2
    return n - k * (k + 1) // 2


def check(n):
    size = 1
    while n > size:
        n, size = n - size, size + 1
    return n
