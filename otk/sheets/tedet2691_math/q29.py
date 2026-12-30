"""ข้อ 29 — 12 with three different sides, 8 isosceles (two of them equilateral).

``check`` compares the arcs; n is the number of points."""
from itertools import combinations

PARAMS = {'n': 6}
ANSWER = 4
VARIANTS = [{'n': 8}]


def solve(n=6):
    good = other = 0
    for a, b, c in combinations(range(n), 3):
        sides = {min(v, n - v) for v in (b - a, c - b, c - a)}
        good += len(sides) < 3
        other += len(sides) == 3
    return other - good


def check(n=6):
    total = n * (n - 1) * (n - 2) // 6
    top = n * ((n - 1) // 2)
    if n % 3 == 0:
        top -= 2 * (n // 3)
    return total - 2 * top

