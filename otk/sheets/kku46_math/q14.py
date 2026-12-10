"""ข้อ 14 — the same figures: degree-4 dots are the n² inner dots less the one that lost two edges, n² − 1 = 195 gives n = 14.

The answer is n. ``solve`` solves n² − 1 = target; ``check`` builds grids until the count matches.
"""

import math

PARAMS = {"target": 195}
ANSWER = 14
VARIANTS = [{"target": 99}, {"target": 3}, {"target": 399}]


def _degrees(n):
    m = n + 2
    edges = set()
    for r in range(m):
        for c in range(m):
            if c + 1 < m:
                edges.add(((r, c), (r, c + 1)))
            if r + 1 < m:
                edges.add(((r, c), (r + 1, c)))
    r = m - 2
    edges.discard(((r, m - 2), (r, m - 1)))     # last horizontal edge of the second-last row
    edges.discard(((r, m - 2), (r + 1, m - 2)))   # the vertical edge below that row's second-last dot
    deg = {}
    for a, b in edges:
        deg[a] = deg.get(a, 0) + 1
        deg[b] = deg.get(b, 0) + 1
    return deg


def solve(target=195):
    n = math.isqrt(target + 1)
    return n if n * n == target + 1 else None


def check(target=195):
    for n in range(1, 60):
        if sum(1 for d in _degrees(n).values() if d == 4) == target:
            return n
    return None
