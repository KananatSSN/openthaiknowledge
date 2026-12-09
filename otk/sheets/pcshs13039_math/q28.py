"""ข้อ 2.13 — with C at the origin and A at height 9 the hypotenuse is y = 9 − x/2; squares standing on CL with a top corner on it
have sides 6, 4 and 8/3, so IJKH has area 64/9.

The answer is the third square's area. ``check`` bisects each square's side in coordinates."""

from fractions import Fraction

PARAMS = {'ab': 3, 'bc': 6}
ANSWER = 64 / 9
VARIANTS = [{'ab': 2}, {'bc': 4}, {'ab': 6, 'bc': 6}]
TOL = 1e-9


def solve(ab=3, bc=6):
    h = Fraction(ab + bc)
    L = h * bc / ab                                    # where the hypotenuse meets CL (first square's corner at (bc, bc))
    x, s = Fraction(0), Fraction(bc)
    for _ in range(2):
        x += s
        s = (h - h * x / L) / (1 + h / L)
    return float(s * s)


def check(ab=3, bc=6):
    h = ab + bc
    F = (bc, bc)
    slope = (F[1] - h) / F[0]
    line = lambda x: h + slope * x
    x, s = 0.0, float(bc)
    for _ in range(2):
        x += s
        lo, hi = 0.0, float(h)
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if m < line(x + m) else (lo, m)
        s = lo
    return s * s
