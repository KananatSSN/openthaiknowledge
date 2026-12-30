"""ข้อ 27 — With the right angle at C: BC = 36, CA = 27, AB = 45. BT = 20 and MT = 15, so ITMC = 486 − 150 − 130 = 206.

``check`` uses coordinates; ci is the 14."""
from fractions import Fraction

PARAMS = {'ci': 14}
ANSWER = 206
VARIANTS = [{'ci': 9}]


def solve(ci=14):
    # the triangles BMT and AIT are cut off; AT = 25 and sin A = 4/5
    return Fraction(36 * 27, 2) - Fraction(20 * 15, 2) - Fraction(27 - ci) * 25 * Fraction(4, 5) / 2


def check(ci=14):
    # C(0, 0), B(36, 0), A(0, 27), M(11, 0), I(0, ci); T is the foot of M on AB
    t = Fraction((36 - 11) * 36, 36 * 36 + 27 * 27)
    foot = (36 - 36 * t, 27 * t)
    pts = [(0, ci), foot, (11, 0), (0, 0)]
    return abs(sum(p[0] * q[1] - p[1] * q[0] for p, q in zip(pts, pts[1:] + pts[:1]))) / 2

