"""ข้อ 28 — x whole: 15 values from −7 to 7 with two y each, 30 pairs; the same for y; the 12 pairs of whole numbers were counted twice: 48.

``check`` collects the points, squares keep the numbers exact; n is the 50."""
from math import isqrt

PARAMS = {'n': 50}
ANSWER = 48
VARIANTS = [{'n': 25}]


def solve(n=50):
    r = isqrt(n)
    one = sum(1 if x * x == n else 2 for x in range(-r, r + 1))
    both = sum(x * x + y * y == n for x in range(-r, r + 1) for y in range(-r, r + 1))
    return 2 * one - both


def check(n=50):
    points = set()                                          # a number is kept as (sign, square)
    r = isqrt(n)
    for k in range(-r, r + 1):
        a, rest = ((k > 0) - (k < 0), k * k), n - k * k
        for sign in ((-1, 1) if rest else (0,)):
            points.add((a, (sign, rest)))
            points.add(((sign, rest), a))
    return len(points)

