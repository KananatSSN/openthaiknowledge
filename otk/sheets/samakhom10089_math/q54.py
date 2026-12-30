"""ข้อ 54 — With half-width u about x = 2 the area is 2u(9 − u²), largest at u = √3: 12√3.

``check`` scans the left corner and matches the right one; c is the constant 5."""
from math import sqrt

PARAMS = {'c': 5}
ANSWER = 12 * 3 ** 0.5
VARIANTS = [{'c': 8}]
TOL = 1e-6


def solve(c=5):
    u = sqrt((c + 4) / 3)
    return 2 * u * (c + 4 - u * u)


def check(c=5):
    left, best = 2 - sqrt(4 + c), 0
    n = 40000
    for k in range(n):
        x = left + (2 - left) * k / n
        y = c + 4 * x - x * x
        # the other point at the same height: the roots of x² − 4x + (y − c) add up to 4
        best = max(best, (4 - 2 * x) * y)
    return best
