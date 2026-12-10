"""ข้อ 8 — C(32, 3) = 4960 triples, less the 4·C(8, 3) = 224 that lie on one side: 4736.

The answer is the count for m marks on each side of a convex k-gon. ``check`` places the marks on a square and tests collinearity."""

PARAMS = {'k': 4, 'm': 8}
ANSWER = 4736
VARIANTS = [{'m': 5}, {'m': 3}, {'m': 10}]
NOTE = "The check covers the square (k = 4), the paper's case."


def solve(k=4, m=8):
    from math import comb
    return comb(k * m, 3) - k * comb(m, 3)


def check(k=4, m=8):
    from itertools import combinations
    from fractions import Fraction as Fr
    corners = [(0, 0), (1, 0), (1, 1), (0, 1)]
    pts = []
    for i in range(4):
        (x0, y0), (x1, y1) = corners[i], corners[(i + 1) % 4]
        for j in range(1, m + 1):
            t = Fr(j, m + 1)
            pts.append((x0 + t * (x1 - x0), y0 + t * (y1 - y0)))
    return sum(1 for P, Q, R in combinations(pts, 3)
               if (Q[0] - P[0]) * (R[1] - P[1]) - (Q[1] - P[1]) * (R[0] - P[0]) != 0)
