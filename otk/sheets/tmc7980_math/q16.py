"""ข้อ 16 — ∠AOB = 130°, so ∠ACB = 65°, ∠BCD = 124° and ∠DAB = 56°.

``check`` uses points on a circle; q is ∠ACD."""
from math import acos, cos, degrees, hypot, radians, sin

PARAMS = {'q': 59}
ANSWER = 56
VARIANTS = [{'q': 50}]


def solve(q=59):
    return 180 - (90 - 25) - q


def check(q=59):
    def pt(t):
        return cos(radians(t)), sin(radians(t))

    def angle(p, v, r):
        a, b = (p[0] - v[0], p[1] - v[1]), (r[0] - v[0], r[1] - v[1])
        return degrees(acos((a[0] * b[0] + a[1] * b[1]) / hypot(*a) / hypot(*b)))
    A, B, D = pt(0), pt(180 - 2 * 25), pt(-2 * q)
    assert abs(angle((0, 0), A, B) - 25) < 1e-9
    C = pt(180)
    assert abs(angle(A, C, D) - q) < 1e-9
    return round(angle(D, A, B), 6)
