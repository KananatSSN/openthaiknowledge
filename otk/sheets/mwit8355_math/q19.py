"""ข้อ 19 — right angle at C, AC = FC = 6 (ABC ≅ FDC) with D and B the midpoints: AB and DF meet at E = (−2, 2) taking C at the origin, and
DEBC has area 6.

The answer is the area. ``solve`` uses AC²/6 (E is the centroid-like point of the two medians); ``check`` intersects the lines and uses the
shoelace formula.
"""

PARAMS = {"s": 6.0}
ANSWER = 6.0
VARIANTS = [{"s": 3.0}, {"s": 12.0}, {"s": 1.0}]
TOL = 1e-9


def solve(s=6.0):
    # DEBC = [DBC] + [DEB]: s²/8 + s²/24 = s²/6
    return s * s / 6


def check(s=6.0):
    A, D, F, B, C = (-s, 0.0), (-s / 2, 0.0), (0.0, s), (0.0, s / 2), (0.0, 0.0)
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = A, B, D, F
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    E = (x1 + t * (x2 - x1), y1 + t * (y2 - y1))
    P = [D, E, B, C]
    return abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) / 2
