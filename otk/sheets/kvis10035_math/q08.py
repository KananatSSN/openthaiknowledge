"""ข้อ 7.2 — with D = (0, 0), C = (s, 0), E = (s/2, s), F = (0, s/2): DE is y = 2x and CF is y = (s − x)/2, meeting at G = (s/5, 2s/5);
[CEG] = 3s²/10 = 54 for s = 6√5.

The answer is the area. ``check`` intersects the lines by Cramer's rule and applies the shoelace formula.
"""

import math

PARAMS = {"s": 6 * math.sqrt(5)}
ANSWER = 54.0
VARIANTS = [{"s": 4.0}, {"s": 10.0}, {"s": 2 * math.sqrt(5)}]
TOL = 1e-9


def solve(s=6 * math.sqrt(5)):
    return 3 * s * s / 10


def check(s=6 * math.sqrt(5)):
    D, C, E, F = (0.0, 0.0), (s, 0.0), (s / 2, s), (0.0, s / 2)

    def line(P, Q):
        a, b = Q[1] - P[1], P[0] - Q[0]
        return a, b, a * P[0] + b * P[1]

    a1, b1, c1 = line(D, E)
    a2, b2, c2 = line(C, F)
    det = a1 * b2 - a2 * b1
    G = ((c1 * b2 - c2 * b1) / det, (a1 * c2 - a2 * c1) / det)
    (x1, y1), (x2, y2), (x3, y3) = C, E, G
    return abs(x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2)) / 2
