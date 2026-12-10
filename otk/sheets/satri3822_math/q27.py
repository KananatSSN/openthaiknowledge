"""ข้อ 27 — the 100° exterior angle leaves 80° inside, so 2x + 80 + 3x + 10 = 180 gives x = 18; 4y = 180 − 64 gives y = 29; the angle
below the parallel mid-line on the right side is co-interior with 3x + 10: x + y + 3z = 116, so z = 23.

The answer is z. The angles' positions are read from the figure as the transcript describes it. ``check`` builds the triangle in
coordinates."""

from fractions import Fraction

PARAMS = {'ext': 100, 'c': 10}
ANSWER = 23
VARIANTS = [{'ext': 110}, {'c': 25}, {'ext': 95, 'c': 15}]
NOTE = 'Variants keep x whole in hundredths.'


def solve(ext=100, c=10):
    x = Fraction(180 - (180 - ext) - c, 5)
    y = (180 - (3 * x + c)) / 4
    z = (180 - (3 * x + c) - x - y) / 3
    return int(z) if z.denominator == 1 else float(z)


def check(ext=100, c=10):
    import math
    def ang(V, P, Q):
        u, w = (P[0] - V[0], P[1] - V[1]), (Q[0] - V[0], Q[1] - V[1])
        cc = (u[0] * w[0] + u[1] * w[1]) / (math.hypot(*u) * math.hypot(*w))
        return math.degrees(math.acos(max(-1.0, min(1.0, cc))))
    for i in range(1, 3600):
        x = i / 100
        L, R = 180 - ext, 3 * x + c
        if abs(2 * x + L + R - 180) < 1e-9:
            break
    B, C = (0.0, 0.0), (10.0, 0.0)
    t = math.tan
    ax = 10 * t(math.radians(R)) / (t(math.radians(L)) + t(math.radians(R)))
    A = (ax, ax * t(math.radians(L)))
    y = (180 - ang(C, A, B)) / 4
    M = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
    below_left = ang(M, (M[0] - 1, M[1]), C)
    z = (below_left - x - y) / 3
    return int(round(z)) if abs(z - round(z)) < 1e-6 else z
