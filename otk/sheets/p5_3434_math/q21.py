"""ข้อ 21 — the figure has 24 triangles (option 2): 10 with apex T and base on the horizontal line, 10 with apex B, and 4 with sides TB, TX and BX.

The figure: T above and B below the middle M of a horizontal line holding k points on each side of M (k = 2: L, P1, M, P2, R), the segment TB, and segments from T and from B to every point except M. The answer is the number of triangles. ``solve`` counts by the cases above; ``check`` builds the points and segments and tests every triple of points for three drawn sides and non-collinearity."""

PARAMS = {'k': 2}
ANSWER = 24
VARIANTS = [{'k': 1}, {'k': 3}, {'k': 4}]


def solve(k=2):
    h = 2 * k + 1
    return 2 * (h * (h - 1) // 2) + (h - 1)


def check(k=2):
    from itertools import combinations
    T, B = (0, 2), (0, -2)
    H = [(x, 0) for x in range(-k, k + 1)]
    lines = [H, [T, (0, 0), B]] + [[T, p] for p in H if p != (0, 0)] + [[B, p] for p in H if p != (0, 0)]
    pts = H + [T, B]
    def joined(p, q):
        return any(p in ln and q in ln for ln in lines)
    def collinear(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) == (q[1] - p[1]) * (r[0] - p[0])
    return sum(1 for p, q, r in combinations(pts, 3)
               if not collinear(p, q, r) and joined(p, q) and joined(q, r) and joined(p, r))
