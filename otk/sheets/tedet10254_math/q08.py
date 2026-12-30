"""ข้อ 8 — Six angles of 36° and five of 72°.

``check`` goes through all pairs; n is the number of lines."""
from itertools import combinations

PARAMS = {'n': 7}
ANSWER = 11
VARIANTS = [{'n': 6}]


def solve(n=7):
    return sum(n - k for k in range(1, n) if 36 * k < 90)


def check(n=7):
    return sum(0 < min(b - a, 360 - b + a) < 90 for a, b in combinations(range(0, 36 * n, 36), 2))

