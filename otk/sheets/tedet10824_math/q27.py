"""ข้อ 27 — 96 = (x − y)(x + y) with even factors.

``check`` searches the squares; n is the 96 and s is the sum of the four printed numbers."""
from math import isqrt

PARAMS = {'n': 96, 's': 33}
ANSWER = 67
VARIANTS = [{'n': 48, 's': 0}]


def solve(n=96, s=33):
    pairs = [((n // k + k) // 2, (n // k - k) // 2) for k in range(1, isqrt(n) + 1) if n % k == 0 and (n // k + k) % 2 == 0]
    return sum(x + y for x, y in pairs) - s


def check(n=96, s=33):
    return sum(x + y for x in range(1, n) for y in range(1, x) if x * x - y * y == n) - s

