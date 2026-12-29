"""ข้อ 21 — Only A, D and E can be right together: squares 36m² that divide 648,000, the largest with three digits being 900.

11 does not divide 648,000, no three-digit square is a multiple of 132, and 999 makes only C right. The printed key gives
576, but 900 = 30² divides 648,000 and is a multiple of 12. ``check`` tests every three-digit number."""
from math import isqrt

PARAMS = {'d': 648000}
ANSWER = 900
VARIANTS = [{'d': 5184}]


def solve(d=648000):
    return max(36 * m * m for m in range(2, 6) if d % (36 * m * m) == 0)


def check(d=648000):
    best = 0
    for n in range(100, 1000):
        said = (isqrt(n) ** 2 == n, n % 11 == 0, sum(map(int, str(n))) == 27, d % n == 0, n % 12 == 0)
        if sum(said) == 3:
            best = n
    return best
