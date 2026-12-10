"""ข้อ 13 — figure n is an (n + 2) × (n + 2) grid of dots missing two edges at one dot near the lower right. Degree-3 dots: the
4(m − 2) edge dots of an m-grid, less the two edge dots that lose an edge: a(n) = 4n − 2, so a(20) = 78.

The answer is a(n). ``solve`` uses the formula; ``check`` builds the grid and counts degrees.
"""

PARAMS = {"n": 20}
ANSWER = 78
VARIANTS = [{"n": 1}, {"n": 2}, {"n": 7}]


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


def solve(n=20):
    return 4 * n - 2


def check(n=20):
    return sum(1 for d in _degrees(n).values() if d == 3)
