"""ข้อ 65 — ∠EFC = 75°, so ∠EFB = 105°, ∠EAB = 75° and the exterior angle x is 105°.

``check`` places two circles through E and F and measures at A."""
import math

PARAMS = {'adc': 105}
ANSWER = 105
VARIANTS = [{'adc': 100}, {'adc': 95}, {'adc': 110}]


def solve(adc=105):
    efb = 180 - (180 - adc)
    return 180 - (180 - efb)


def check(adc=105):
    # E above F; the line through E is tilted by adc − 90 against the level line through F
    E, F, t = (0.0, 1.0), (0.0, -1.0), math.radians(8)
    efc = math.radians(180 - adc)                # direction of FC from FE, turned to the left
    fc = (-math.sin(efc), math.cos(efc))
    ea = (math.cos(t), math.sin(t))

    def second(P, d, centre):                    # other intersection of the line P + s·d
        s = -2 * ((P[0] - centre[0]) * d[0] + (P[1] - centre[1]) * d[1])
        return (P[0] + s * d[0], P[1] + s * d[1])

    left, right = (-1.7, 0.0), (1.4, 0.0)        # centres on the axis of EF
    D, A = second(E, ea, left), second(E, ea, right)
    C, B = second(F, fc, left), second(F, fc, right)

    def angle(p, q, r):
        m, n = (p[0] - q[0], p[1] - q[1]), (r[0] - q[0], r[1] - q[1])
        return math.degrees(math.acos((m[0] * n[0] + m[1] * n[1]) / math.hypot(*m) / math.hypot(*n)))

    assert abs(angle(E, D, C) - adc) < 1e-6
    return 180 - angle(E, A, B)
