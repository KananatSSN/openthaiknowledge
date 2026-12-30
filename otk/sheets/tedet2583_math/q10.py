"""ข้อ 10 — The triangles ABE and BCD are congruent, so ∠BFC = 120° = ∠DFE.

``check`` measures with coordinates; n is 3 for the triangle, 4 for a square with the same marks on the sides."""
from cmath import phase, rect
from math import degrees, pi

PARAMS = {'n': 3}
ANSWER = 120
VARIANTS = [{'n': 4}]


def solve(n=3):
    return 180 - (180 - 360 // n)


def check(n=3):
    w = rect(1, 2 * pi / n)
    A, B, C = 1 + 0j, w, w * w
    out = set()
    for t in (0.2, 0.4, 0.7):
        D = B + t * (A - B)
        E = A + t * ((C if n == 3 else w ** (n - 1)) - A)
        u, v = E - B, D - C
        k = ((C - B).conjugate() * v).imag / (u.conjugate() * v).imag
        F = B + k * u
        # DFE and BFC are vertical angles
        out.add(round(degrees(abs(phase((D - F) / (E - F)))), 6))
    return out.pop() if len(out) == 1 else None

