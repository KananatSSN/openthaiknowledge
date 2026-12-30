"""ข้อ 4 — C + D is the alternate angle of the angle on the right of B, so B + C + D = 180° − A.

``check`` measures a star with coordinates; a is the 75."""
from cmath import phase
from math import degrees, radians, tan

PARAMS = {'a': 75}
ANSWER = 105
VARIANTS = [{'a': 70}]


def solve(a=75):
    return 180 - a


def check(a=75):
    T, P, Q, L = 3j, complex(-3 / tan(radians(a)), 0), 1.4 + 0j, -2.5 + 1.7j

    def angle(p, v, r):
        return degrees(abs(phase((p - v) / (r - v))))
    assert abs(angle(T - 1, T, P) - a) < 1e-9
    return round(angle(P, T, Q) + angle(L + 1, L, Q) + angle(L, Q, T), 6)

