"""ข้อ 24 — two equilateral triangles forming a hexagram: each triangle is 9 small triangles (a central hexagon of 6 and 3 tips), the 6 shaded
tips are 72, so a small triangle is 12 and the two triangles together are 2·9·12 = 216.

The answer is the sum of the two triangles' areas. ``check`` builds the hexagram in coordinates and measures a triangle and a tip.
"""

import math

PARAMS = {"S": 72.0}
ANSWER = 216.0
VARIANTS = [{"S": 6.0}, {"S": 120.0}, {"S": 1.0}]
TOL = 1e-9


def solve(S=72.0):
    return 2 * 9 * S / 6


def check(S=72.0):
    def area(P):
        return abs(sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))) / 2

    R = 1.0
    T1 = [(R * math.cos(math.pi / 2 + 2 * math.pi * k / 3), R * math.sin(math.pi / 2 + 2 * math.pi * k / 3)) for k in range(3)]
    rho = R / math.sqrt(3)                        # the central hexagon's corners (where the two triangles' sides cross)
    hexagon = [(rho * math.cos(math.pi / 6 + math.pi * k / 3), rho * math.sin(math.pi / 6 + math.pi * k / 3)) for k in range(6)]
    tips_total = 2 * (area(T1) - area(hexagon))
    scale = S / tips_total
    return 2 * area(T1) * scale
