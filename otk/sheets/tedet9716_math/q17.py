"""ข้อ 17 — The triangles ACE and DCB are congruent, so ∠APB = 180° − 60°.

``check`` measures with coordinates; g is the angle 60 at C."""
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'g': 60}
ANSWER = 120
VARIANTS = [{'g': 50}]


def solve(g=60):
    return 180 - g


def check(g=60):
    out = set()
    for s, t in ((3, 2), (5, 2), (4, 4)):        # isosceles triangles with the angle g at C = 0
        A, B = -s + 0j, t + 0j
        D, E = rect(s, radians(180 - g)), rect(t, radians(g))
        u, v = E - A, D - B
        k = ((B - A).conjugate() * v).imag / (u.conjugate() * v).imag
        P = A + k * u
        out.add(round(degrees(abs(phase((A - P) / (B - P)))), 6))
    return out.pop() if len(out) == 1 else None

