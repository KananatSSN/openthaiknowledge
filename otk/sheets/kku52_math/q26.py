"""ข้อ 26 — the pentagon (2, 10), (12, 8), (12, 4), (6, 4), (4, 2) has area 48 (shoelace).

The answer is the area. ``check`` uses Pick's theorem, counting lattice points."""

from fractions import Fraction

PARAMS = {'pts': ((2, 10), (12, 8), (12, 4), (6, 4), (4, 2))}
ANSWER = 48
VARIANTS = [{'pts': ((0, 0), (4, 0), (4, 3))}, {'pts': ((2, 10), (12, 8), (12, 4), (4, 2))}, {'pts': ((0, 0), (6, 0), (6, 6), (3, 9), (0, 6))}]


def solve(pts=((2, 10), (12, 8), (12, 4), (6, 4), (4, 2))):
    s = sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))
    v = Fraction(abs(s), 2)
    return int(v) if v.denominator == 1 else float(v)


def check(pts=((2, 10), (12, 8), (12, 4), (6, 4), (4, 2))):
    from math import gcd
    B = sum(gcd(abs(x2 - x1), abs(y2 - y1)) for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))

    def inside(px, py):
        c = False
        for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
            if (y1 > py) != (y2 > py) and px < x1 + (py - y1) * (x2 - x1) / (y2 - y1):
                c = not c
        return c

    def on_edge(px, py):
        return any((px - x1) * (y2 - y1) == (py - y1) * (x2 - x1) and min(x1, x2) <= px <= max(x1, x2) and min(y1, y2) <= py <= max(y1, y2)
                   for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))

    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    n_in = sum(1 for x in range(min(xs), max(xs) + 1) for y in range(min(ys), max(ys) + 1) if inside(x, y) and not on_edge(x, y))
    v = Fraction(2 * n_in + B - 2, 2)
    return int(v) if v.denominator == 1 else float(v)
