"""ข้อ 24 — 16 with legs 1, 4 with legs 2 and 8 slanted.

``check`` turns one leg about each point; n is the number of points in a row."""
from itertools import combinations

PARAMS = {'n': 3}
ANSWER = 28
VARIANTS = [{'n': 4}]


def solve(n=3):
    p = [(x, y) for x in range(n) for y in range(n)]
    found = 0
    for t in combinations(p, 3):
        a, b, c = sorted((q[0] - r[0]) ** 2 + (q[1] - r[1]) ** 2 for q, r in combinations(t, 2))
        found += a == b and a + b == c
    return found


def check(n=3):
    inside = lambda x, y: 0 <= x < n and 0 <= y < n
    return sum(inside(x + a, y + b) and inside(x - b, y + a) for x in range(n) for y in range(n) for a in range(-n, n + 1) for b in range(-n, n + 1) if (a, b) != (0, 0))

