"""ข้อ 21 — a 3 × 2 block of unit squares, each with its diagonal from upper left to lower right. Isosceles right triangles along the
drawn lines: 12 halves of unit squares, 2 with legs 2 along the grid and 2 with legs √2·… in total 16.

The answer is the count. ``solve`` builds triangles from each right-angle vertex and pair of perpendicular directions; ``check`` tests
every three lattice points.
"""

from itertools import combinations

PARAMS = {"cols": 3, "rows": 2}
ANSWER = 16
VARIANTS = [{"cols": 1, "rows": 1}, {"cols": 2, "rows": 2}, {"cols": 4, "rows": 3}]


def _segments(cols, rows):
    seg = set()
    for x in range(cols + 1):
        for y in range(rows):
            seg.add(frozenset({(x, y), (x, y + 1)}))
    for y in range(rows + 1):
        for x in range(cols):
            seg.add(frozenset({(x, y), (x + 1, y)}))
    for x in range(cols):
        for y in range(1, rows + 1):
            seg.add(frozenset({(x, y), (x + 1, y - 1)}))      # upper-left to lower-right
    return seg


def _drawn(P, Q, seg):
    dx, dy = Q[0] - P[0], Q[1] - P[1]
    g = max(abs(dx), abs(dy))
    if g == 0 or not (dx == 0 or dy == 0 or dx == -dy):
        return False
    sx, sy = dx // g, dy // g
    return all(frozenset({(P[0] + i * sx, P[1] + i * sy), (P[0] + (i + 1) * sx, P[1] + (i + 1) * sy)}) in seg for i in range(g))


def solve(cols=3, rows=2):
    seg = _segments(cols, rows)
    pts = [(x, y) for x in range(cols + 1) for y in range(rows + 1)]
    found = set()
    dirs = [((1, 0), (0, 1)), ((1, 0), (0, -1)), ((-1, 0), (0, 1)), ((-1, 0), (0, -1)), ((1, -1), (1, 1)), ((1, -1), (-1, -1)),
            ((-1, 1), (1, 1)), ((-1, 1), (-1, -1))]
    for P in pts:
        for u, v in dirs:
            for k in range(1, max(cols, rows) + 1):
                Q = (P[0] + k * u[0], P[1] + k * u[1])
                R = (P[0] + k * v[0], P[1] + k * v[1])
                if _drawn(P, Q, seg) and _drawn(P, R, seg) and _drawn(Q, R, seg):
                    found.add(frozenset({P, Q, R}))
    return len(found)


def check(cols=3, rows=2):
    seg = _segments(cols, rows)
    pts = [(x, y) for x in range(cols + 1) for y in range(rows + 1)]
    n = 0
    for P, Q, R in combinations(pts, 3):
        if not (_drawn(P, Q, seg) and _drawn(Q, R, seg) and _drawn(P, R, seg)):
            continue
        d = sorted(((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) for a, b in ((P, Q), (Q, R), (P, R)))
        if d[0] == d[1] and d[0] + d[1] == d[2]:
            n += 1
    return n
