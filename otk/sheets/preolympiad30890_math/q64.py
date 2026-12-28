"""ข้อ 64 — DF is the axis of symmetry, so ∠CDF = 54° and 108° + 54° = 162°.

A regular n-gon with n odd: the angle at C plus the angle between DC and the axis through D.
``check`` measures from coordinates."""
import math

PARAMS = {'n': 5}
ANSWER = 162
VARIANTS = [{'n': 7}, {'n': 9}, {'n': 3}]


def solve(n=5):
    return 1.5 * (180 * (n - 2) / n)


def check(n=5):
    P = [(math.cos(2 * math.pi * k / n), math.sin(2 * math.pi * k / n)) for k in range(n)]

    def angle(p, q, r):
        u, v = (p[0] - q[0], p[1] - q[1]), (r[0] - q[0], r[1] - q[1])
        return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v)))

    a, b = P[n // 2], P[n // 2 + 1]              # the side opposite vertex P[0] = D
    mid = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    return angle(P[0], P[1], P[2]) + angle(P[1], P[0], mid)
