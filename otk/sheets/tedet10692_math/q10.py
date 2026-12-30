"""ข้อ 10 — 4 · 3/2.

``check`` collects the lines from coordinates; p lists the points."""
from itertools import combinations

PARAMS = {'p': ((0, 3), (2, 0), (6, 2), (5, 6))}
ANSWER = 6
VARIANTS = [{'p': ((0, 3), (2, 0), (6, 2), (5, 6), (3, 9))}]


def solve(p=((0, 3), (2, 0), (6, 2), (5, 6))):
    return len(p) * (len(p) - 1) // 2


def check(p=((0, 3), (2, 0), (6, 2), (5, 6))):
    lines = set()
    for (x, y), (u, v) in combinations(p, 2):
        a, b = v - y, x - u
        lines.add(frozenset(k for k, (s, t) in enumerate(p) if a * (s - x) + b * (t - y) == 0))
    return len(lines)

