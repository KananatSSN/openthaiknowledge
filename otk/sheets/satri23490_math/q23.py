"""ข้อ 23 — a band round a 2 × 4 block of touching circles of diameter 14 has straight runs 2 × 42 + 2 × 14 = 112 plus one full circle
(44): 156 m.

The answer is the band's length with π = 22/7. ``check`` walks round the corner circles adding straight runs and arcs."""

from fractions import Fraction

PARAMS = {'d': 14, 'rows': 2, 'cols': 4}
ANSWER = 156
VARIANTS = [{'cols': 3}, {'d': 7}, {'rows': 3, 'cols': 3}]


def solve(d=14, rows=2, cols=4):
    v = 2 * (cols - 1) * d + 2 * (rows - 1) * d + Fraction(22, 7) * d
    return int(v) if v.denominator == 1 else float(v)


def check(d=14, rows=2, cols=4):
    corners = [(0, 0), ((cols - 1) * d, 0), ((cols - 1) * d, (rows - 1) * d), (0, (rows - 1) * d)]
    straight = sum(abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in zip(corners, corners[1:] + corners[:1]))
    arcs = 4 * (22 / 7 * d / 4)                      # a quarter turn at each corner
    v = straight + arcs
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
