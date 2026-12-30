"""ข้อ 2 — A hexagon.

``check`` draws the diagonals; p is the perimeter."""
from itertools import combinations

PARAMS = {'p': 54}
ANSWER = 9
VARIANTS = [{'p': 63}]


def solve(p=54):
    n = p // 9
    return n * (n - 3) // 2


def check(p=54):
    n = p // 9
    return sum(b - a not in (1, n - 1) for a, b in combinations(range(n), 2))

