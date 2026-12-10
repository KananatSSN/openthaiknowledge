"""ข้อ 4 — PF₁ + PF₂ = 10 = 2a, so a = 5; c = 2 gives b² = 21 and the ellipse x²/21 + y²/25 = 1.

The answer is (the x² denominator, the y² denominator). ``check`` locates P from its two focal distances
and solves x²/(A − c²) + y²/A = 1 for A."""

import math

PARAMS = {'c': 2, 'd1': 7, 'd2': 3}
ANSWER = (21, 25)
VARIANTS = [{'d1': 6, 'd2': 4}, {'c': 3, 'd1': 8, 'd2': 4}, {'c': 1, 'd1': 2, 'd2': 2}]


def solve(c=2, d1=7, d2=3):
    a2 = ((d1 + d2) / 2) ** 2
    return (a2 - c * c, a2)


def check(c=2, d1=7, d2=3):
    py = (d1 * d1 - d2 * d2) / (4 * c)               # foci (0, −c) and (0, c)
    px2 = d1 * d1 - (py + c) ** 2
    # px²/(A − c²) + py²/A = 1  ⇒  A² − (px² + py² + c²)A + py²c² = 0, larger root
    s = px2 + py * py + c * c
    A = (s + math.sqrt(s * s - 4 * py * py * c * c)) / 2
    return (A - c * c, A)
