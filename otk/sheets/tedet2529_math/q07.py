"""ข้อ 7 — 6, 6 and 4 corners.

``check`` gets the corners from the edges and faces; m is the 8 corners."""
PARAMS = {'m': 8}
ANSWER = 3
VARIANTS = [{'m': 9}]


def solve(m=8):
    prism = lambda n: 2 * n
    pyramid = lambda n: n + 1
    return sum(v < m for v in (prism(3), prism(4), prism(5), pyramid(5), pyramid(3)))


def check(m=8):
    # edges and faces of the five solids; the flat figures do not count
    solids = ((9, 5), (12, 6), (15, 7), (10, 6), (6, 4))
    return sum(e - f + 2 < m for e, f in solids)

