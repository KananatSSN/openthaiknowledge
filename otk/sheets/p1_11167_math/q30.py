"""ข้อ 30 — a convex quadrilateral with both diagonals drawn has 8 triangles: 4 small ones round the crossing and 4 made of two small ones.

The answer is the number of triangles. ``solve`` checks the diagonals cross inside and counts 4 small + 4 halves; ``check`` builds the points and lines and tests every triple."""

PARAMS = {'quad': [(0, 0), (1, 4), (5, 4), (6, 0)]}
ANSWER = 8
VARIANTS = [{'quad': [(0, 0), (0, 3), (3, 3), (3, 0)]}, {'quad': [(0, 0), (2, 5), (4, 4), (7, 0)]}, {'quad': [(1, 0), (0, 2), (3, 3), (4, 1)]}]


def solve(quad=[(0, 0), (1, 4), (5, 4), (6, 0)]):
    A, B, C, D = quad
    def side(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    convex = side(A, C, B) * side(A, C, D) < 0 and side(B, D, A) * side(B, D, C) < 0
    return 4 + 4 if convex else None


def check(quad=[(0, 0), (1, 4), (5, 4), (6, 0)]):
    from fractions import Fraction
    from itertools import combinations
    A, B, C, D = [tuple(map(Fraction, p)) for p in quad]
    def cross(p, q, r, s):
        d = (q[0] - p[0]) * (s[1] - r[1]) - (q[1] - p[1]) * (s[0] - r[0])
        t = ((r[0] - p[0]) * (s[1] - r[1]) - (r[1] - p[1]) * (s[0] - r[0])) / d
        return (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
    X = cross(A, C, B, D)
    lines = [[A, B], [B, C], [C, D], [D, A], [A, X, C], [B, X, D]]
    pts = [A, B, C, D, X]
    def joined(p, q):
        return any(p in ln and q in ln for ln in lines)
    def col(p, q, r):
        return (q[0] - p[0]) * (r[1] - p[1]) == (q[1] - p[1]) * (r[0] - p[0])
    return sum(1 for p, q, r in combinations(pts, 3) if not col(p, q, r) and joined(p, q) and joined(q, r) and joined(p, r))
