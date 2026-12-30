"""ข้อ 26 — With B = 3β, C = 3γ and β + γ = 34°: (180 − 2β − γ) + (180 − β − 2γ) + (180 − β − γ) = 540 − 4 · 34 = 404.

``check`` measures the angles with coordinates; A is the 78°."""
from math import acos, cos, degrees, hypot, radians, sin, tan

PARAMS = {'A': 78}
ANSWER = 404
VARIANTS = [{'A': 60}]


def solve(A=78):
    return 540 - 4 * (180 - A) / 3


def check(A=78):
    values = set()
    for beta in (12, 15, 20):
        gamma = (180 - A) / 3 - beta

        def meet(p, q):                                     # rays from B = (0, 0) and C = (1, 0)
            u, v = tan(radians(p)), tan(radians(q))
            x = v / (u + v)
            return x, u * x

        def angle(p, v, q):
            a, b = (p[0] - v[0], p[1] - v[1]), (q[0] - v[0], q[1] - v[1])
            return degrees(acos((a[0] * b[0] + a[1] * b[1]) / hypot(*a) / hypot(*b)))
        B, C = (0.0, 0.0), (1.0, 0.0)
        E, F, D = meet(2 * beta, gamma), meet(beta, 2 * gamma), meet(beta, gamma)
        assert sin(radians(beta)) * cos(radians(gamma)) > 0
        values.add(round(angle(B, E, C) + angle(C, F, B) + angle(E, D, F), 6))
    assert len(values) == 1
    return values.pop()
