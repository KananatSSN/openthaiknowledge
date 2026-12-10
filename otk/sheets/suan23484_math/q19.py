"""ข้อ 19 — with the 12-cm square and the marked quarter points, the shaded triangles and quadrilaterals add to 63 cm² (shoelace).

The answer is the shaded area. ``s`` is the side. ``check`` counts small cells inside the shaded pieces."""

from fractions import Fraction

PARAMS = {'s': 12}
ANSWER = 63
VARIANTS = [{'s': 8}, {'s': 16}, {'s': 4}]
TOL = 0.2
NOTE = 'Points as the transcript describes them: R and S on MN, T and U on PQ, each 3 cm from the ends.'


def solve(s=12):
    h = Fraction(s, 2)
    q = Fraction(s, 4)
    A, B, C, D = (0, s), (s, s), (s, 0), (0, 0)
    V = (h, h)
    R, Sp, T, U = (h, s - q), (h, q), (q, h), (s - q, h)
    shoe = lambda P: abs(sum(p[0] * r[1] - r[0] * p[1] for p, r in zip(P, P[1:] + P[:1]))) / 2
    v = shoe([A, T, R]) + shoe([B, R, V, U]) + shoe([D, T, V, Sp]) + shoe([Sp, U, C])
    return int(v) if v.denominator == 1 else float(v)


def check(s=12):
    h, q = s / 2, s / 4
    pieces = [[(0, s), (q, h), (h, s - q)], [(s, s), (h, s - q), (h, h), (s - q, h)], [(0, 0), (q, h), (h, h), (h, q)], [(h, q), (s - q, h), (s, 0)]]
    def inside(poly, x, y):
        c = False
        for i in range(len(poly)):
            (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % len(poly)]
            if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
                c = not c
        return c
    n = 240
    cell = (s / n) ** 2
    cnt = sum(1 for i in range(n) for j in range(n) if any(inside(p, (i + 0.5) * s / n, (j + 0.5) * s / n) for p in pieces))
    return round(cnt * cell, 1)
