"""ข้อ 2.6 — AD = BD makes ∠DAB = ∠DBA = 54°, so ∠ABC = 126° and the sector is 126/360·(22/7)·196 = 215.6: 10a = 2156.

The answer is 10a. ``check`` builds the parallelogram in coordinates and measures ∠ABC."""

from fractions import Fraction

PARAMS = {'adb': 72, 'r': 14}
ANSWER = 2156
VARIANTS = [{'adb': 40}, {'r': 7}, {'adb': 90, 'r': 21}]


def solve(adb=72, r=14):
    abc = 180 - Fraction(180 - adb, 2)
    v = 10 * abc / 360 * Fraction(22, 7) * r * r
    return int(v) if v.denominator == 1 else float(v)


def check(adb=72, r=14):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        c = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, c))))

    base = (180 - adb) / 2
    A, B = (0.0, 0.0), (10.0, 0.0)
    D = (5.0, 5.0 * math.tan(math.radians(base)))
    C = (B[0] + D[0] - A[0], B[1] + D[1] - A[1])
    v = 10 * ang(B, A, C) / 360 * 22 / 7 * r * r
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
