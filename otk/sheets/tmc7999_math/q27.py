"""ข้อ 27 — D is the middle of the arc from C to B through A; by the theorem of the broken chord CE = EA + AB = 2565.

``check`` uses points on a circle and scales; ab is AB."""
from math import cos, hypot, sin

PARAMS = {'ab': 1282}
ANSWER = 2565
VARIANTS = [{'ab': 1000}]


def solve(ab=1282):
    return ab + 1283


def check(ab=1282):
    # D = angle 0, C = −u, B = u, A between D and B at the angle a; choose a so that AB : AE is right
    u, lo, hi = 2.0, 0.001, 1.999
    for _ in range(200):
        a = (lo + hi) / 2
        A, B, C = (cos(a), sin(a)), (cos(u), sin(u)), (cos(u), -sin(u))
        AC = hypot(A[0] - C[0], A[1] - C[1])
        t = ((1 - A[0]) * (C[0] - A[0]) + (0 - A[1]) * (C[1] - A[1])) / AC
        AB = hypot(A[0] - B[0], A[1] - B[1])
        lo, hi = (a, hi) if AB * 1283 > ab * t else (lo, a)
    return round((AC - t) * 1283 / t, 4)

