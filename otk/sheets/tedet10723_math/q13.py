"""ข้อ 13 — The triangles ADC and CEB are congruent, so ∠BFC = 180° − 60°.

``check`` measures with coordinates; n is the number of corners of the triangle."""
from cmath import phase, rect
from math import degrees, pi

PARAMS = {'n': 3}
ANSWER = 120
VARIANTS = [{'n': 4}]


def solve(n=3):
    # the same argument in a regular n-gon gives its angle's supplement
    return 180 - (180 - 360 // n)


def check(n=3):
    w = rect(1, 2 * pi / n)
    A, C, B = 1 + 0j, w, w * w
    # AD on the side AB (n = 3) or on the side before A, CE on CA
    D0 = B if n == 3 else w ** (n - 1)
    out = set()
    for t in (0.2, 0.5, 0.7):
        D, E = A + t * (D0 - A), C + t * (A - C)
        u, v = E - B, D - C
        k = ((C - B).conjugate() * v).imag / (u.conjugate() * v).imag
        F = B + k * u
        out.add(round(degrees(abs(phase((B - F) / (C - F)))), 6))
    return out.pop() if len(out) == 1 else None

