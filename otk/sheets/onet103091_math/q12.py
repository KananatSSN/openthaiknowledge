"""ข้อ 12 — The triangles ACP and BDP are congruent, so angle 1 = angle 4; angle 2 equals angle 3 instead. The answer is the option number.

``check`` measures with coordinates; cd is the half length of CD (AB has 5)."""
from math import acos, hypot

PARAMS = {'cd': 6}
ANSWER = 2
VARIANTS = [{'cd': 5}]


def solve(cd=6):
    return 2 if cd != 5 else None


def check(cd=6):
    a, c = (-3, 4), (-cd * 0.8, -cd * 0.6)                     # P = (0, 0)
    b, d = (3, -4), (-c[0], -c[1])

    def angle(p, v, r):
        s, t = (p[0] - v[0], p[1] - v[1]), (r[0] - v[0], r[1] - v[1])
        return acos((s[0] * t[0] + s[1] * t[1]) / hypot(*s) / hypot(*t))

    def dist(p, r):
        return hypot(p[0] - r[0], p[1] - r[1])
    o = (0, 0)
    ok = (abs(dist(a, c) - dist(b, d)) < 1e-9 and dist(a, o) == dist(b, o) and dist(c, o) == dist(d, o), abs(angle(o, a, c) - angle(o, d, b)) < 1e-9,
          abs(dist(a, c) - dist(b, d)) < 1e-9, abs((c[0] - a[0]) * (d[1] - b[1]) - (c[1] - a[1]) * (d[0] - b[0])) < 1e-9)
    return next((k for k, v in enumerate(ok, 1) if not v), None)

