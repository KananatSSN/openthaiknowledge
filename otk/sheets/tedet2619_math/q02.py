"""ข้อ 2 — 4 triangles and 2 quadrilaterals.

``check`` counts the pieces by their corners; p lists the corners of the pieces."""
PARAMS = {'p': (4, 4, 3, 3, 3, 3)}
ANSWER = 42
VARIANTS = [{'p': (4, 4, 3, 3, 3, 4)}]


def solve(p=(4, 4, 3, 3, 3, 3)):
    return 10 * p.count(3) + p.count(4)


def check(p=(4, 4, 3, 3, 3, 3)):
    tri = sum(4 - k for k in p)
    return int(str(tri) + str(len(p) - tri))

