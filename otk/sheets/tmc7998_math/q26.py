"""ข้อ 26 — D is the middle of the arc from B to C through A; by the theorem of the broken chord CE = EA + AB = 4041.

``check`` uses points on a circle and scales; ab is AB."""
from math import cos, hypot, sin

PARAMS = {'ab': 2020}
ANSWER = 4041
VARIANTS = [{'ab': 1000}]


def solve(ab=2020):
    return ab + 2021


def check(ab=2020):
    # D = angle 0, C = −u, B = u, A between D and B at the angle a; choose a so that AB : AE is right
    u, lo, hi = 2.0, 0.001, 1.999
    for _ in range(200):
        a = (lo + hi) / 2
        A, B, C = (cos(a), sin(a)), (cos(u), sin(u)), (cos(u), -sin(u))
        AC = hypot(A[0] - C[0], A[1] - C[1])
        t = ((1 - A[0]) * (C[0] - A[0]) + (0 - A[1]) * (C[1] - A[1])) / AC
        AB = hypot(A[0] - B[0], A[1] - B[1])
        lo, hi = (a, hi) if AB * 2021 > ab * t else (lo, a)
    return round((AC - t) * 2021 / t, 4)

