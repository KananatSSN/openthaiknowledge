"""ข้อ 25 — AE = 4, and CE falls 4 over 2 cm.

``check`` finds G as the meeting point of AF and CE; g is GI in halves of a centimetre."""
from fractions import Fraction

PARAMS = {'g': 3}
ANSWER = 1
VARIANTS = [{'g': 2}]


def solve(g=3):
    area = Fraction(6) * (4 + Fraction(8, 3)) / 2
    AE = area * 2 / 4 - 6
    return 4 - Fraction(g, 2) * 4 / (6 - AE)


def check(g=3):
    # E = (e, 4) with the same area; H is on AD, so HG is the drop of CE at this place
    for k in range(1, 60):
        e = Fraction(k, 10)
        pts = [(0, 4), (0, 0), (6, 0), (e, 4)]
        if abs(sum(a * y - x * b for (a, b), (x, y) in zip(pts, pts[1:] + pts[:1]))) == 40:
            t = Fraction(g, 2) / (6 - e)         # the part of CE from C to G
            return 4 * (1 - t)
    return None

