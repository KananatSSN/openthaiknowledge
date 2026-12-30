"""ข้อ 27 — ∠FDE = ∠FBP + ∠ECP = 141° − 72° = 69°.

``check`` builds points P with coordinates; A is the angle at A."""
from math import acos, cos, degrees, hypot, radians, sin

PARAMS = {'A': 72}
ANSWER = 69
VARIANTS = [{'A': 60}]


def solve(A=72):
    return 141 - A


def check(A=72):
    def ray(p, q):                                          # rays from B = (0, 0) and C = (1, 0)
        u, v = sin(radians(p)) / cos(radians(p)), sin(radians(q)) / cos(radians(q))
        x = v / (u + v)
        return x, u * x

    def foot(p, a, b):
        dx, dy = b[0] - a[0], b[1] - a[1]
        t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
        return a[0] + t * dx, a[1] + t * dy
    values = set()
    for beta, x in ((50, 15), (55, 20), (47, 25)):
        T, P = ray(beta, 180 - A - beta), ray(x, 180 - 141 - x)
        D, E, F = (P[0], 0.0), foot(P, (1.0, 0.0), T), foot(P, (0.0, 0.0), T)
        u, v = (F[0] - D[0], F[1]), (E[0] - D[0], E[1])
        values.add(round(degrees(acos((u[0] * v[0] + u[1] * v[1]) / hypot(*u) / hypot(*v))), 6))
    assert len(values) == 1
    return values.pop()
