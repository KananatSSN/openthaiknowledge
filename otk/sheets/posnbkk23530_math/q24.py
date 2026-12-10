"""ข้อ 24 — with the 20 red points on the diameter and the 4 green on the arc, a quadrilateral uses at most two diameter points:
C(4, 4) + C(4, 3)·20 + C(4, 2)·C(20, 2) = 1 + 80 + 1140 = 1221.

The answer is the count for r points on the diameter and g on the arc. ``check`` places the points and drops sets with three collinear."""

PARAMS = {'r': 20, 'g': 4}
ANSWER = 1221
VARIANTS = [{'r': 10}, {'g': 6}, {'r': 8, 'g': 5}]
NOTE = "Read as all 20 red points on the diameter (not its ends) and the 4 green on the arc, which the transcript's answer needs."


def solve(r=20, g=4):
    from math import comb
    return comb(g, 4) + comb(g, 3) * r + comb(g, 2) * comb(r, 2)


def check(r=20, g=4):
    import math
    from itertools import combinations
    pts = [(-1 + 2 * (i + 1) / (r + 1), 0.0) for i in range(r)]
    pts += [(math.cos(math.pi * (j + 1) / (g + 1)), math.sin(math.pi * (j + 1) / (g + 1))) for j in range(g)]
    col = lambda P, Q, R: abs((Q[0] - P[0]) * (R[1] - P[1]) - (Q[1] - P[1]) * (R[0] - P[0])) < 1e-12
    return sum(1 for q in combinations(pts, 4) if not any(col(*t) for t in combinations(q, 3)))
