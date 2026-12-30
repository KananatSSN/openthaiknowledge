"""ข้อ 7 — Pieces with 3, 4 and 5 sides.

``check`` counts the corners of every piece from the crossing points; k lists the cuts (0 long slanted, 1 steep, 2 rising, 3 level)."""
from fractions import Fraction
from itertools import combinations, product

PARAMS = {'k': (0, 1, 2, 3)}
ANSWER = 3
VARIANTS = [{'k': (0, 3)}]


SQUARE = ((0, 0), (256, 0), (256, 256), (0, 256))
LINES = (((0, 0), (240, 256)), ((128, 0), (48, 256)), ((0, 256), (256, 57)), ((0, 192), (256, 192)))


def side(line, p):
    (a, b), (c, d) = line
    return (c - a) * (p[1] - b) - (d - b) * (p[0] - a)


def solve(k=(0, 1, 2, 3)):
    pieces = [[(Fraction(x), Fraction(y)) for x, y in SQUARE]]
    for line in (LINES[i] for i in k):
        new = []
        for p in pieces:
            parts = ([], [])
            for a, b in zip(p, p[1:] + p[:1]):
                u, v = side(line, a), side(line, b)
                if u >= 0:
                    parts[0].append(a)
                if u <= 0:
                    parts[1].append(a)
                if u * v < 0:
                    t = u / (u - v)
                    m = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
                    parts[0].append(m)
                    parts[1].append(m)
            new += [q for q in parts if len(q) > 2]
        pieces = new
    return len({len(p) for p in pieces})


def check(k=(0, 1, 2, 3)):
    lines = [LINES[i] for i in k]
    edges = list(zip(SQUARE, SQUARE[1:] + SQUARE[:1]))
    points = set()
    for m, n in combinations(lines + edges, 2):
        (a, b), (c, d) = m
        u, v = side(n, (a, b)), side(n, (c, d))
        if u != v:
            t = Fraction(u, u - v)
            x, y = a + t * (c - a), b + t * (d - b)
            if 0 <= x <= 256 and 0 <= y <= 256:
                points.add((x, y))
    corners = {}
    for p in points:
        signs = [(1, -1) if side(n, p) == 0 else ((1,) if side(n, p) > 0 else (-1,)) for n in lines]
        for piece in product(*signs):
            corners[piece] = corners.get(piece, 0) + 1
    return len({v for v in corners.values() if v > 2})

