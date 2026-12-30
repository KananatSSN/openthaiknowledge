"""ข้อ 26 — The square has two creases along its diagonals: 4 small and 4 large triangles.

``check`` tests all triples of points; c is the number of creases."""
from itertools import combinations

PARAMS = {'c': 2}
ANSWER = 8
VARIANTS = [{'c': 1}]


def solve(c=2):
    return 2 if c == 1 else 4 + 4


def check(c=2):
    p = [(1, 0), (0, 1), (-1, 0), (0, -1)] + [(0, 0)] * (c == 2)
    lines = [set(p[k:k + 1] + [p[(k + 1) % 4]]) for k in range(4)] + [{(1, 0), (-1, 0), (0, 0)}, {(0, 1), (0, -1), (0, 0)}][:c]
    def right(t):
        a, b, d = sorted((u[0] - v[0]) ** 2 + (u[1] - v[1]) ** 2 for u, v in combinations(t, 2))
        return a + b == d
    return sum(right(t) and all(any({u, v} <= w for w in lines) for u, v in combinations(t, 2)) and not any(set(t) <= w for w in lines) for t in combinations(p, 3))

