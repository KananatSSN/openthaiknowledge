"""ข้อ 20 — 15 + 15 with a horizontal side and 4 more.

``check`` tries all sets of four points; m is the 3 matches of the upper line."""
from itertools import combinations

PARAMS = {'m': 3}
ANSWER = 34
VARIANTS = [{'m': 2}]


def solve(m=3):
    level = m * (m + 1) // 2                     # pairs of points on the upper line
    pairs = level + (m + 1) * m // 2             # sides of the height of one row, two rows
    tall = m * (m - 1) // 2                      # sides through both rows
    return 2 * (pairs + tall) + (m + 1)


def check(m=3):
    P = [(2 * i + 1, 1) for i in range(m + 1)] + [(2 * i, 0) for i in range(m + 2)] + [(2 * i + 1, -1) for i in range(m + 1)]
    S = set(P)
    def line(p, q):
        x, y = q[0] - p[0], q[1] - p[1]
        if y == 0:
            return True                          # both points are on a line of matches
        return abs(x) == abs(y) and all((p[0] + x // abs(y) * k, p[1] + y // abs(y) * k) in S for k in range(abs(y)))
    n = 0
    for a, b, c in combinations(sorted(P), 3):
        for p, q, r in ((a, b, c), (b, a, c), (c, a, b)):   # p is opposite the fourth point
            d = (q[0] + r[0] - p[0], q[1] + r[1] - p[1])
            area = (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
            if d in S and area and line(p, q) and line(p, r) and line(q, d) and line(r, d):
                n += 1
    return n // 4

