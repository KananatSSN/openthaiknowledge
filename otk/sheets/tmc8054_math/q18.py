"""ข้อ 18 — A = Q + M − 180°, B = M + N − 180°, C = N + O − 180°, F = P + Q − 180° and D + E = O + P (angles of the pentagon MNOPQ), so the sum is
2 · 540° − 720° = 360°.

``check`` measures the figure with coordinates; base = False leaves out the angles at D and E."""
from math import acos, atan2, degrees, hypot

PARAMS = {'base': True}
ANSWER = 360
TOL = 1e-6
VARIANTS = [{'base': False}]
PENTAGON = ((0.0, 2.0), (2.0, 1.2), (1.8, -1.0), (-1.7, -1.3), (-2.0, 1.0))


def solve(base=True):
    if base:
        return 2 * (5 * 180 - 360) - 4 * 180
    # without D and E the angles at the corners O and P are missing: 360° − O − P
    total = 360.0
    for k in (2, 3):
        (a, b), (c, d), (e, f) = PENTAGON[k - 1], PENTAGON[k], PENTAGON[k + 1]
        u, v = (a - c, b - d), (e - c, f - d)
        total -= degrees(acos((u[0] * v[0] + u[1] * v[1]) / hypot(*u) / hypot(*v)))
    return total


def check(base=True):
    m, n, o, p, q = PENTAGON

    def cut(a, b, c, d):
        ux, uy, vx, vy = b[0] - a[0], b[1] - a[1], d[0] - c[0], d[1] - c[1]
        t = ((c[0] - a[0]) * vy - (c[1] - a[1]) * vx) / (ux * vy - uy * vx)
        return (a[0] + t * ux, a[1] + t * uy)

    def angle(u, v, w):
        d = abs(degrees(atan2(u[1] - v[1], u[0] - v[0]) - atan2(w[1] - v[1], w[0] - v[0])))
        return min(d, 360 - d)
    a, b, c, f = cut(p, q, n, m), cut(q, m, o, n), cut(m, n, p, o), cut(m, q, o, p)
    e = (p[0] + 0.3 * (p[0] - q[0]), p[1] + 0.3 * (p[1] - q[1]))            # E and D on the longer sides QP and NO
    d = (o[0] + 0.4 * (o[0] - n[0]), o[1] + 0.4 * (o[1] - n[1]))
    tips = angle(q, a, m) + angle(m, b, n) + angle(n, c, o) + angle(p, f, q)
    return tips + (angle(o, d, e) + angle(p, e, d) if base else 0)

