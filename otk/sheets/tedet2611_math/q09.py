"""ข้อ 9 — 7 in the upper strip and one at each leg.

``check`` compares areas in slanted coordinates; w is the upper edge 4."""
PARAMS = {'w': 4}
ANSWER = 9
VARIANTS = [{'w': 5}]


def solve(w=4):
    return (w + (w - 1)) + 2


def check(w=4):
    # corners in slanted coordinates, where a small triangle has the double area 1
    p = [(0, 0), (w, 0), (w - 2, 2), (w - 2, 1), (1, 1), (0, 2)]
    area = sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(p, p[1:] + p[:1]))
    return abs(area)

