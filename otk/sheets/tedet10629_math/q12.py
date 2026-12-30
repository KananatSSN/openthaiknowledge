"""ข้อ 12 — Eight quadrilaterals and four triangles; the two pieces in the middle have five sides.

``check`` cuts a real square; n is the number of lines on each side of the centre."""
from fractions import Fraction

PARAMS = {'n': 3}
ANSWER = 4
VARIANTS = [{'n': 2}]


def solve(n=3):
    # the end strips give two triangles each, the other strips two quadrilaterals each
    return 2 * 2 * (n - 1) - 2 * 2


def check(n=3):
    side = 2 * (n + 1)
    pieces = [[(0, 0), (side, 0), (side, side), (0, side)]]
    # lines a·x + b·y = c: the diagonal and the lines across
    lines = [(1, -1, 0)] + [(1, 1, c) for k in range(1, n + 1) for c in (2 * k, 2 * side - 2 * k)]
    for a, b, c in lines:
        parts = []
        for p in pieces:
            for s in (1, -1):
                new = []
                for (x, y), (u, v) in zip(p, p[1:] + p[:1]):
                    d, e = s * (a * x + b * y - c), s * (a * u + b * v - c)
                    if d >= 0:
                        new.append((x, y))
                    if d * e < 0:
                        t = Fraction(d, d - e)
                        new.append((x + t * (u - x), y + t * (v - y)))
                if len(set(new)) > 2:
                    parts.append(new)
        pieces = parts
    corners = [len(set(p)) for p in pieces]
    return corners.count(4) - corners.count(3)

