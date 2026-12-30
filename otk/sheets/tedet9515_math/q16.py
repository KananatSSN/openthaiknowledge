"""ข้อ 16 — (x − 3)(y − 3) is 1, 4, 9, 16 or 25.

``check`` tests all throws; n is the 8 faces."""
from math import isqrt

PARAMS = {'n': 8}
ANSWER = 9
VARIANTS = [{'n': 6}]


def solve(n=8):
    a = range(-2, n - 2)
    return sum(u * v in {k * k for k in range(1, n)} for u in a for v in a)


def check(n=8):
    return sum(x * y - 3 * x - 3 * y + 9 > 0 and isqrt(x * y - 3 * x - 3 * y + 9) ** 2 == x * y - 3 * x - 3 * y + 9 for x in range(1, n + 1) for y in range(1, n + 1))

