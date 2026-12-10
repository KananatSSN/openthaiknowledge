"""ข้อ 1.27 — with the unlabelled sides filled in, the outline's vertices give an area of 344 by the shoelace formula.

The answer is the area. ``pts`` are the vertices read from the figure. ``check`` counts unit squares inside."""

from fractions import Fraction

PARAMS = {'pts': ((0, 0), (10, 0), (10, 4), (14, 4), (14, 2), (18, 2), (18, 4), (22, 4), (22, 12), (18, 12), (18, 18), (6, 18), (6, 20), (0, 20))}
ANSWER = 344
VARIANTS = [{'pts': ((0, 0), (10, 0), (10, 4), (14, 4), (14, 2), (18, 2), (18, 4), (22, 4), (22, 18), (0, 18))}, {'pts': ((0, 0), (10, 0), (10, 10), (0, 10))}, {'pts': ((0, 0), (10, 0), (10, 4), (14, 4), (14, 20), (0, 20))}]


def solve(pts=((0, 0), (10, 0), (10, 4), (14, 4), (14, 2), (18, 2), (18, 4), (22, 4), (22, 12), (18, 12), (18, 18), (6, 18), (6, 20), (0, 20))):
    v = Fraction(abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))), 2)
    return int(v) if v.denominator == 1 else float(v)


def check(pts=((0, 0), (10, 0), (10, 4), (14, 4), (14, 2), (18, 2), (18, 4), (22, 4), (22, 12), (18, 12), (18, 18), (6, 18), (6, 20), (0, 20))):
    def inside(x, y):
        c = False
        n = len(pts)
        for i in range(n):
            (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % n]
            if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
                c = not c
        return c
    W = max(p[0] for p in pts)
    H = max(p[1] for p in pts)
    return sum(1 for i in range(W) for j in range(H) if inside(i + 0.5, j + 0.5))
